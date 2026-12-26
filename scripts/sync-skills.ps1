[CmdletBinding()]
param(
    [Parameter()]
    [ValidateNotNullOrEmpty()]
    [string]$Project,

    [Parameter()]
    [switch]$AllowBranch
)

$ErrorActionPreference = 'Stop'
if ($Project -and $AllowBranch) {
    throw 'Use either -Project or -AllowBranch, not both.'
}
$playbook = (Resolve-Path -LiteralPath (Join-Path $PSScriptRoot '..')).ProviderPath
$sourcePrefixDirectory = Join-Path $playbook '.agents/skills'
$hexPattern = '^[0-9a-f]{40}([0-9a-f]{24})?\z'
# Install from one pinned commit: ignored and untracked source files never reach a target.
$commit = & git -C $playbook rev-parse --verify --quiet 'HEAD^{commit}'
if ($LASTEXITCODE -ne 0 -or "$commit" -cnotmatch $hexPattern) {
    throw 'Cannot sync: cannot resolve the playbook HEAD commit.'
}
$changes = & git -C $playbook status --porcelain --untracked-files=all -- .agents/skills/ LICENSE
if ($LASTEXITCODE -ne 0) {
    throw 'Cannot inspect the playbook Git status.'
}
if ($changes) {
    throw 'Cannot sync: the playbook has uncommitted skill or LICENSE changes.'
}
$branch = & git -C $playbook symbolic-ref --quiet --short HEAD
if ($LASTEXITCODE -ne 0 -and $LASTEXITCODE -ne 1) {
    throw 'Cannot inspect the playbook Git branch.'
}
if ($LASTEXITCODE -ne 0) {
    $branch = ''
}
if ($branch -ne 'main') {
    $ref = if ($branch) { $branch } else { 'a detached HEAD' }
    if ($Project) {
        throw "Cannot sync into a project from ${ref}: check out main in the playbook."
    }
    if (-not $AllowBranch) {
        throw "Cannot sync from ${ref}: check out main or pass -AllowBranch."
    }
}
$version = & git -C $playbook rev-parse --short $commit
if ($LASTEXITCODE -ne 0) {
    throw 'Cannot read the playbook version.'
}
$gitCommand = (Get-Command git -CommandType Application -ErrorAction Stop | Select-Object -First 1).Source

# Add old playbook skill names here when retiring or renaming a skill.
$RETIRED_SKILLS = @()
# Each target records "skill<TAB>sha256" for the skills sync installed; sync-skills.sh shares it.
$manifestFile = '.playbook-sync-manifest'
$namePattern = '^[A-Za-z0-9][A-Za-z0-9._-]*\z'
$recordPattern = '^([A-Za-z0-9][A-Za-z0-9._-]*)\t([0-9a-f]{64})\z'
$utf8 = [Text.UTF8Encoding]::new($false)
$sha256 = [Security.Cryptography.SHA256]::Create()
$separator = [IO.Path]::DirectorySeparatorChar

function Get-Entry([string]$Path) {
    Get-Item -LiteralPath $Path -Force -ErrorAction Ignore
}

function Test-Link($Item) {
    [bool]($Item.Attributes -band [IO.FileAttributes]::ReparsePoint)
}

function Get-Hex([byte[]]$Bytes) {
    ([BitConverter]::ToString($Bytes) -replace '-', '').ToLowerInvariant()
}

# Returns why a path cannot be digested or replaced safely, or '' for a plain directory tree.
function Get-UnsafeReason([string]$Path) {
    $item = Get-Item -LiteralPath $Path -Force
    if (Test-Link $item) {
        return 'is a link'
    }
    if (-not $item.PSIsContainer) {
        return 'is not a directory'
    }
    foreach ($child in Get-ChildItem -LiteralPath $Path -Recurse -Force) {
        if (Test-Link $child) {
            return 'contains a link or special file'
        }
    }
    return ''
}

# Hashes the "<file sha256>  ./<relative path>" lines sorted by UTF-8 bytes, as sync-skills.sh
# does, so edited, added, and deleted files all change the digest.
function Get-TreeDigest([string]$Path) {
    $root = [IO.Path]::GetFullPath($Path).TrimEnd($separator) + $separator
    $files = @(Get-ChildItem -LiteralPath $Path -File -Recurse -Force)
    $keys = [string[]]::new($files.Count)
    $lines = [string[]]::new($files.Count)
    for ($index = 0; $index -lt $files.Count; $index++) {
        $relative = './' + $files[$index].FullName.Substring($root.Length).Replace($separator, '/')
        $keys[$index] = [BitConverter]::ToString($utf8.GetBytes($relative))
        $fileHash = Get-Hex ($sha256.ComputeHash([IO.File]::ReadAllBytes($files[$index].FullName)))
        $lines[$index] = "$fileHash  $relative`n"
    }
    [Array]::Sort($keys, $lines, [StringComparer]::Ordinal)
    Get-Hex ($sha256.ComputeHash($utf8.GetBytes(-join $lines)))
}

# Stage the snapshot privately; only this validated directory is removed on exit.
$tempRoot = [IO.Path]::GetFullPath([IO.Path]::GetTempPath())
$staging = Join-Path $tempRoot ('playbook-sync.' + [guid]::NewGuid().ToString('N'))
if (Get-Entry $staging) {
    throw "Cannot sync: the staging directory already exists: $staging"
}
[IO.Directory]::CreateDirectory($staging) | Out-Null
try {
    function Stop-Snapshot([string]$Reason) {
        throw "Cannot sync: the playbook commit $version $Reason"
    }

    # Runs Git in the playbook and streams its raw standard output into a file, without text decoding.
    function Invoke-GitToFile([string]$Arguments, [string]$OutputPath) {
        $info = [Diagnostics.ProcessStartInfo]::new($gitCommand, $Arguments)
        $info.WorkingDirectory = $playbook
        $info.UseShellExecute = $false
        $info.RedirectStandardOutput = $true
        $process = [Diagnostics.Process]::Start($info)
        try {
            $output = [IO.File]::Open($OutputPath, [IO.FileMode]::CreateNew, [IO.FileAccess]::Write)
            try {
                $process.StandardOutput.BaseStream.CopyTo($output)
            } finally {
                $output.Dispose()
            }
            $process.WaitForExit()
            return $process.ExitCode -eq 0
        } finally {
            $process.Dispose()
        }
    }

    # Accepts printable ASCII names that every supported file system stores as written.
    function Test-SafePath([string]$Path) {
        if ($Path -cnotmatch '^[A-Za-z0-9 ._+@=,~#&()/-]+\z' -or $Path.StartsWith('/') -or $Path.EndsWith('/')) {
            return $false
        }
        foreach ($part in $Path.Split('/')) {
            if ($part -eq '' -or $part -eq '.' -or $part -eq '..' -or $part.EndsWith('.') -or
                $part.EndsWith(' ') -or $part -ieq '.git') {
                return $false
            }
        }
        return $true
    }

    # Validate the whole blob list before writing any file.
    $treeList = Join-Path $staging 'tree'
    $sourceDirectory = Join-Path $staging 'skills'
    [IO.Directory]::CreateDirectory($sourceDirectory) | Out-Null
    if (-not (Invoke-GitToFile "ls-tree -r -z --full-tree $commit -- .agents/skills LICENSE" $treeList)) {
        Stop-Snapshot 'cannot be listed.'
    }
    $blobs = [Collections.Generic.List[object]]::new()
    $skillNames = [Collections.Generic.List[string]]::new()
    $licenseId = ''
    $entries = $utf8.GetString([IO.File]::ReadAllBytes($treeList)).Split([char]0)
    foreach ($entry in $entries) {
        if ($entry -eq '') {
            continue
        }
        $tab = $entry.IndexOf("`t")
        $path = if ($tab -ge 0) { $entry.Substring($tab + 1) } else { '' }
        if ($tab -lt 0 -or -not (Test-SafePath $path)) {
            Stop-Snapshot "has an unsafe path: $path"
        }
        $meta = $entry.Substring(0, $tab).Split(' ')
        switch -CaseSensitive ($meta[0]) {
            '100644' { break }
            '100755' { break }
            '120000' { Stop-Snapshot "has a link: $path" }
            '160000' { Stop-Snapshot "has a submodule: $path" }
            default { Stop-Snapshot "has a special entry: $path" }
        }
        if ($meta.Count -ne 3 -or $meta[1] -cne 'blob' -or $meta[2] -cnotmatch $hexPattern) {
            Stop-Snapshot "has an unreadable entry: $path"
        }
        if ($path -ceq 'LICENSE') {
            $licenseId = $meta[2]
            continue
        }
        $relative = $path.Substring('.agents/skills/'.Length)
        $slash = $relative.IndexOf('/')
        if ($slash -lt 0) {
            continue # Loose files beside the skills are not installed.
        }
        $name = $relative.Substring(0, $slash)
        if ($name -cnotmatch $namePattern) {
            Stop-Snapshot "has a skill with an invalid name: $name"
        }
        if (-not $skillNames.Contains($name)) {
            $skillNames.Add($name)
        }
        $blobs.Add([pscustomobject]@{ Path = $relative; Id = $meta[2]; Mode = $meta[0] })
    }
    if (-not $licenseId) {
        Stop-Snapshot 'has no regular LICENSE file.'
    }
    if ($skillNames.Count -eq 0) {
        throw 'Cannot sync: the playbook has no skills.'
    }
    $blobPaths = [Collections.Generic.HashSet[string]]::new([StringComparer]::Ordinal)
    foreach ($blob in $blobs) {
        $blobPaths.Add($blob.Path) | Out-Null
    }
    foreach ($name in $skillNames) {
        if (-not $blobPaths.Contains("$name/SKILL.md")) {
            Stop-Snapshot "has a skill without SKILL.md: $name"
        }
    }
    $folded = [Collections.Generic.Dictionary[string, string]]::new([StringComparer]::Ordinal)
    foreach ($blob in $blobs) {
        $relative = $blob.Path
        while ($relative) {
            $key = $relative.ToLowerInvariant()
            if ($folded.ContainsKey($key) -and $folded[$key] -cne $relative) {
                Stop-Snapshot "has paths that differ only by case: $key"
            }
            $folded[$key] = $relative
            $slash = $relative.LastIndexOf('/')
            $relative = if ($slash -ge 0) { $relative.Substring(0, $slash) } else { '' }
        }
    }

    # Write each blob byte for byte; Git applies no checkout filters to cat-file blob.
    $canChmod = ($IsLinux -or $IsMacOS) -and (Get-Command chmod -CommandType Application -ErrorAction Ignore)
    foreach ($blob in $blobs) {
        $file = Join-Path $sourceDirectory $blob.Path
        [IO.Directory]::CreateDirectory((Split-Path -Parent $file)) | Out-Null
        if (-not (Invoke-GitToFile "cat-file blob $($blob.Id)" $file)) {
            Stop-Snapshot "cannot be read: $($blob.Path)"
        }
        if ($blob.Mode -ceq '100755' -and $canChmod) {
            & chmod +x -- $file
        }
    }
    $licenseSource = Join-Path $staging 'LICENSE'
    if (-not (Invoke-GitToFile "cat-file blob $licenseId" $licenseSource)) {
        Stop-Snapshot 'cannot be read: LICENSE'
    }
    $licenseBytes = [IO.File]::ReadAllBytes($licenseSource)
    $licenseHash = Get-Hex ($sha256.ComputeHash($licenseBytes))

    $skills = @(foreach ($name in $skillNames) { Get-Item -LiteralPath (Join-Path $sourceDirectory $name) -Force })
    $sourceDigests = [Collections.Generic.Dictionary[string, string]]::new([StringComparer]::Ordinal)
    foreach ($skill in $skills) {
        $sourceDigests[$skill.Name] = Get-TreeDigest $skill.FullName
    }
    foreach ($name in $RETIRED_SKILLS) {
        if ($name -cnotmatch $namePattern -or $skills.Name -ccontains $name) {
            throw "Cannot sync: invalid retired skill name: $name"
        }
    }

    if ($Project) {
        $targets = @(
            (Join-Path $Project '.agents/skills'),
            (Join-Path $Project '.claude/skills')
        )
    } else {
        $userHome = if ($env:HOME) { $env:HOME } else { $HOME }
        $targets = @(
            (Join-Path $userHome '.claude/skills'),
            (Join-Path $userHome '.agents/skills')
        )
    }

    # Reject directory links before removal: their destinations may be outside the target.
    function Assert-PlainDirectoryPath([string]$Path) {
        $current = Get-Item -LiteralPath $Path -Force
        while ($null -ne $current) {
            if (Test-Link $current) {
                throw "Cannot sync through a directory link: $($current.FullName)"
            }
            $current = $current.Parent
        }
    }

    # Validate every resolved target and skill path before replacing any skill.
    $sourcePrefix = [IO.Path]::GetFullPath($sourcePrefixDirectory).TrimEnd($separator) + $separator
    for ($index = 0; $index -lt $targets.Count; $index++) {
        [IO.Directory]::CreateDirectory($targets[$index]) | Out-Null
        $target = (Resolve-Path -LiteralPath $targets[$index]).ProviderPath
        Assert-PlainDirectoryPath $target
        $targetPrefix = $target.TrimEnd($separator) + $separator
        if ($targetPrefix.StartsWith($sourcePrefix, [StringComparison]::OrdinalIgnoreCase)) {
            throw "Cannot sync into the playbook skill source: $target"
        }
        foreach ($name in @($skills.Name) + $RETIRED_SKILLS) {
            $destination = [IO.Path]::GetFullPath((Join-Path $target $name))
            if (-not $destination.StartsWith($targetPrefix, [StringComparison]::OrdinalIgnoreCase)) {
                throw "Skill path escapes the sync target: $destination"
            }
        }
        $targets[$index] = $target
    }

    # Plan every target before changing any: replace only absent or unchanged recorded copies.
    $problems = [Collections.Generic.List[string]]::new()
    $warnings = [Collections.Generic.List[string]]::new()
    $plans = [Collections.Generic.List[object]]::new()
    foreach ($target in $targets) {
        $licenseDestination = Join-Path $target 'PLAYBOOK_LICENSE'
        $licenseEntry = Get-Entry $licenseDestination
        if ($licenseEntry -and ((Test-Link $licenseEntry) -or $licenseEntry.PSIsContainer)) {
            $problems.Add("${licenseDestination}: is not a regular file")
        }

        $manifest = Join-Path $target $manifestFile
        $recorded = [Collections.Generic.Dictionary[string, string]]::new([StringComparer]::Ordinal)
        $item = Get-Entry $manifest
        if ($item -and ((Test-Link $item) -or $item.PSIsContainer)) {
            $problems.Add("${manifest}: is not a regular file")
        } elseif ($item) {
            $lines = $utf8.GetString([IO.File]::ReadAllBytes($manifest)).Split("`n")
            for ($line = 0; $line -lt $lines.Count; $line++) {
                if ($line -eq $lines.Count - 1 -and $lines[$line] -eq '') {
                    break
                }
                $match = [regex]::Match($lines[$line], $recordPattern)
                if (-not $match.Success) {
                    $problems.Add("${manifest}:$($line + 1): is not a skill<TAB>sha256 record")
                } elseif ($recorded.ContainsKey($match.Groups[1].Value)) {
                    $problems.Add("${manifest}:$($line + 1): repeats $($match.Groups[1].Value)")
                } else {
                    $recorded[$match.Groups[1].Value] = $match.Groups[2].Value
                }
            }
        }

        if ($licenseEntry -and -not (Test-Link $licenseEntry) -and -not $licenseEntry.PSIsContainer) {
            $existingLicenseHash = Get-Hex ($sha256.ComputeHash([IO.File]::ReadAllBytes($licenseDestination)))
            if ($existingLicenseHash -cne $licenseHash) {
                if (-not $recorded.ContainsKey('PLAYBOOK_LICENSE')) {
                    $problems.Add("${licenseDestination}: differs from the playbook LICENSE and was not installed by sync")
                } elseif ($existingLicenseHash -cne $recorded['PLAYBOOK_LICENSE']) {
                    $problems.Add("${licenseDestination}: has local changes since the last sync")
                }
            }
        }

        $plan = [pscustomobject]@{
            Target  = $target
            Replace = [Collections.Generic.List[string]]::new()
            Retire  = [Collections.Generic.List[string]]::new()
            Records = [Collections.Generic.List[string]]::new()
        }
        $plan.Records.Add("PLAYBOOK_LICENSE`t$licenseHash")
        foreach ($skill in $skills) {
            $name = $skill.Name
            $destination = Join-Path $target $name
            $plan.Records.Add("$name`t$($sourceDigests[$name])")
            if (-not (Get-Entry $destination)) {
                $plan.Replace.Add($name)
                continue
            }
            $reason = Get-UnsafeReason $destination
            if ($reason) {
                $problems.Add("${destination}: $reason")
                continue
            }
            $current = Get-TreeDigest $destination
            $baseline = if ($recorded.ContainsKey($name)) { $recorded[$name] } else { '' }
            if ($current -ceq $sourceDigests[$name]) {
                continue # An identical copy, recorded or not, is adopted as is.
            }
            if ($current -ceq $baseline) {
                $plan.Replace.Add($name)
            } elseif ($baseline) {
                $problems.Add("${destination}: has local changes since the last sync")
            } else {
                $problems.Add("${destination}: differs from the playbook and was not installed by sync")
            }
        }

        foreach ($name in $RETIRED_SKILLS) {
            $destination = Join-Path $target $name
            if (-not (Get-Entry $destination)) {
                continue
            }
            $baseline = if ($recorded.ContainsKey($name)) { $recorded[$name] } else { '' }
            if ($baseline -and -not (Get-UnsafeReason $destination) -and (Get-TreeDigest $destination) -ceq $baseline) {
                $plan.Retire.Add($name)
            } else {
                $warnings.Add("${destination}: kept retired skill with local or unrecorded content")
            }
        }

        # Keep records of names this playbook neither ships nor retires.
        foreach ($name in $recorded.Keys) {
            if ($name -cne 'PLAYBOOK_LICENSE' -and $skills.Name -cnotcontains $name -and $RETIRED_SKILLS -cnotcontains $name) {
                $plan.Records.Add("$name`t$($recorded[$name])")
            }
        }
        $plans.Add($plan)
    }

    if ($Project) {
        $stamp = Join-Path $targets[0] 'PLAYBOOK_VERSION'
        $item = Get-Entry $stamp
        if ($item -and ((Test-Link $item) -or $item.PSIsContainer)) {
            $problems.Add("${stamp}: is not a regular file")
        }
    }

    # Apply the plan only while the playbook still points at the snapshot commit.
    $current = & git -C $playbook rev-parse --verify --quiet 'HEAD^{commit}'
    if ($LASTEXITCODE -ne 0 -or "$current" -cne $commit) {
        $problems.Add("${playbook}: HEAD moved from $version while sync was running")
    }

    foreach ($warning in $warnings) {
        [Console]::Error.WriteLine("Warning: $warning")
    }
    if ($problems.Count -gt 0) {
        [Console]::Error.WriteLine('Cannot sync: nothing was changed because these paths need attention:')
        foreach ($problem in $problems) {
            [Console]::Error.WriteLine("  $problem")
        }
        [Console]::Error.WriteLine('Move a local skill or conflicting file aside, reconcile its changes, or repair the manifest, then retry.')
        exit 1
    }

    foreach ($plan in $plans) {
        foreach ($name in $plan.Retire) {
            Remove-Item -LiteralPath (Join-Path $plan.Target $name) -Recurse -Force
        }
        foreach ($name in $plan.Replace) {
            $destination = Join-Path $plan.Target $name
            if (Get-Entry $destination) {
                Remove-Item -LiteralPath $destination -Recurse -Force
            }
            Copy-Item -LiteralPath (Join-Path $sourceDirectory $name) -Destination $destination -Recurse -Force
        }
        $licenseDestination = Join-Path $plan.Target 'PLAYBOOK_LICENSE'
        $licenseEntry = Get-Entry $licenseDestination
        if (-not $licenseEntry -or (Get-Hex ($sha256.ComputeHash([IO.File]::ReadAllBytes($licenseDestination)))) -cne $licenseHash) {
            [IO.File]::WriteAllBytes($licenseDestination, $licenseBytes)
        }
        $records = $plan.Records.ToArray()
        [Array]::Sort($records, [StringComparer]::Ordinal)
        [IO.File]::WriteAllText((Join-Path $plan.Target $manifestFile), ($records -join "`n") + "`n", $utf8)
        Write-Output "Synced $($skills.Count) skills to $($plan.Target)"
    }

    if ($Project) {
        [IO.File]::WriteAllText($stamp, "$version`n", $utf8)
    }
} finally {
    $stagingItem = Get-Entry $staging
    if ($stagingItem -and $stagingItem.PSIsContainer -and -not (Test-Link $stagingItem) -and
        (Split-Path -Leaf $staging) -cmatch '^playbook-sync\.[0-9a-f]{32}\z') {
        Remove-Item -LiteralPath $staging -Recurse -Force
    }
}
