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
$sourceDirectory = Join-Path $playbook '.agents/skills'
$changes = & git -C $playbook status --porcelain --untracked-files=all -- .agents/skills/
if ($LASTEXITCODE -ne 0) {
    throw 'Cannot inspect the playbook Git status.'
}
if ($changes) {
    throw 'Cannot sync: the playbook has uncommitted skill changes.'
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
$version = & git -C $playbook rev-parse --short HEAD
if ($LASTEXITCODE -ne 0) {
    throw 'Cannot read the playbook version.'
}

# Add old playbook skill names here when retiring or renaming a skill.
$RETIRED_SKILLS = @()
$skills = @(Get-ChildItem -LiteralPath $sourceDirectory -Directory)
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
        if ($current.Attributes -band [IO.FileAttributes]::ReparsePoint) {
            throw "Cannot sync through a directory link: $($current.FullName)"
        }
        $current = $current.Parent
    }
}

# Validate every resolved target and removal path before replacing any skill.
$separator = [IO.Path]::DirectorySeparatorChar
$sourcePrefix = [IO.Path]::GetFullPath($sourceDirectory).TrimEnd($separator) + $separator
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
        if (Test-Path -LiteralPath $destination) {
            Assert-PlainDirectoryPath $destination
        }
    }
    $targets[$index] = $target
}

foreach ($target in $targets) {
    foreach ($name in @($skills.Name) + $RETIRED_SKILLS) {
        $destination = Join-Path $target $name
        if (Test-Path -LiteralPath $destination) {
            Remove-Item -LiteralPath $destination -Recurse -Force
        }
    }
    foreach ($skill in $skills) {
        Copy-Item -LiteralPath $skill.FullName -Destination (Join-Path $target $skill.Name) -Recurse -Force
    }
    Write-Output "Synced $($skills.Count) skills to $target"
}

if ($Project) {
    $stamp = Join-Path $targets[0] 'PLAYBOOK_VERSION'
    [IO.File]::WriteAllText($stamp, "$version`n", [Text.UTF8Encoding]::new($false))
}
