<#
.SYNOPSIS
    Scaffolds a new project from the engineering-playbook templates.

.DESCRIPTION
    Copies the right templates into your project directory based on the
    type of project you're creating. Interactive menu — pick what applies.

.EXAMPLE
    .\scaffold.ps1 -Target C:\projects\my-new-app
#>

param(
    [Parameter(Mandatory)]
    [string]$Target
)

$PlaybookRoot = $PSScriptRoot
$Templates    = Join-Path $PlaybookRoot "templates"

# ── Ensure target exists ──────────────────────────────────────────────
if (-not (Test-Path $Target)) {
    New-Item -ItemType Directory -Path $Target -Force | Out-Null
}

# ── Always copy ───────────────────────────────────────────────────────
Write-Host ""
Write-Host "  Scaffolding into: $Target" -ForegroundColor Cyan
Write-Host ""

Copy-Item (Join-Path $Templates "project\README.md")  (Join-Path $Target "README.md")
Copy-Item (Join-Path $Templates "github\LICENSE-MIT")  (Join-Path $Target "LICENSE")
Write-Host "  [+] README.md" -ForegroundColor Green
Write-Host "  [+] LICENSE" -ForegroundColor Green

# ── Interactive questions ─────────────────────────────────────────────
function Ask([string]$Question) {
    $answer = Read-Host "  $Question (y/N)"
    return $answer -eq 'y' -or $answer -eq 'Y'
}

Write-Host ""

# AI agents
if (Ask "Use AI coding agents? (CLAUDE.md + GEMINI.md + AGENTS.md)") {
    Copy-Item (Join-Path $Templates "agents\CLAUDE.md")  (Join-Path $Target "CLAUDE.md")
    Copy-Item (Join-Path $Templates "agents\GEMINI.md")  (Join-Path $Target "GEMINI.md")
    Copy-Item (Join-Path $Templates "agents\AGENTS.md")  (Join-Path $Target "AGENTS.md")
    Write-Host "  [+] CLAUDE.md" -ForegroundColor Green
    Write-Host "  [+] GEMINI.md" -ForegroundColor Green
    Write-Host "  [+] AGENTS.md" -ForegroundColor Green
}

# Public/open-source
if (Ask "Public or open-source repository?") {
    Copy-Item (Join-Path $Templates "github\SECURITY.md")        (Join-Path $Target "SECURITY.md")
    Copy-Item (Join-Path $Templates "github\CONTRIBUTING.md")    (Join-Path $Target "CONTRIBUTING.md")
    Copy-Item (Join-Path $Templates "github\CODE_OF_CONDUCT.md") (Join-Path $Target "CODE_OF_CONDUCT.md")
    Copy-Item (Join-Path $Templates "github\CHANGELOG.md")       (Join-Path $Target "CHANGELOG.md")
    Write-Host "  [+] SECURITY.md" -ForegroundColor Green
    Write-Host "  [+] CONTRIBUTING.md" -ForegroundColor Green
    Write-Host "  [+] CODE_OF_CONDUCT.md" -ForegroundColor Green
    Write-Host "  [+] CHANGELOG.md" -ForegroundColor Green

    # GitHub templates
    $ghIssue = Join-Path $Target ".github\ISSUE_TEMPLATE"
    New-Item -ItemType Directory -Path $ghIssue -Force | Out-Null
    Copy-Item (Join-Path $Templates "github\ISSUE_TEMPLATE\bug_report.md")     (Join-Path $ghIssue "bug_report.md")
    Copy-Item (Join-Path $Templates "github\ISSUE_TEMPLATE\feature_request.md") (Join-Path $ghIssue "feature_request.md")
    Copy-Item (Join-Path $Templates "github\PULL_REQUEST_TEMPLATE.md")          (Join-Path $Target ".github\PULL_REQUEST_TEMPLATE.md")
    Write-Host "  [+] .github/ISSUE_TEMPLATE/*" -ForegroundColor Green
    Write-Host "  [+] .github/PULL_REQUEST_TEMPLATE.md" -ForegroundColor Green
}

# Technical docs
if (Ask "Complex project? (docs/ folder)") {
    $docs = Join-Path $Target "docs"
    New-Item -ItemType Directory -Path $docs -Force | Out-Null

    Copy-Item (Join-Path $Templates "project\PROJECT.md")             (Join-Path $docs "PROJECT.md")
    Copy-Item (Join-Path $Templates "project\ARCHITECTURE.md")        (Join-Path $docs "ARCHITECTURE.md")
    Copy-Item (Join-Path $Templates "project\DEVELOPMENT.md")         (Join-Path $docs "DEVELOPMENT.md")
    Copy-Item (Join-Path $Templates "project\TESTING.md")             (Join-Path $docs "TESTING.md")
    Copy-Item (Join-Path $Templates "project\DEPLOYMENT.md")          (Join-Path $docs "DEPLOYMENT.md")
    Copy-Item (Join-Path $Templates "project\DEVELOPMENT-ROADMAP.md") (Join-Path $docs "DEVELOPMENT-ROADMAP.md")
    Write-Host "  [+] docs/PROJECT.md" -ForegroundColor Green
    Write-Host "  [+] docs/ARCHITECTURE.md" -ForegroundColor Green
    Write-Host "  [+] docs/DEVELOPMENT.md" -ForegroundColor Green
    Write-Host "  [+] docs/TESTING.md" -ForegroundColor Green
    Write-Host "  [+] docs/DEPLOYMENT.md" -ForegroundColor Green
    Write-Host "  [+] docs/DEVELOPMENT-ROADMAP.md" -ForegroundColor Green
}

# Design documentation
if (Ask "Design documentation? (design/ folder)") {
    $design = Join-Path $Target "design"
    New-Item -ItemType Directory -Path $design -Force | Out-Null

    Copy-Item (Join-Path $Templates "design\DESIGN-STANDARD.template.md")  (Join-Path $design "DESIGN-STANDARD.md")
    Copy-Item (Join-Path $Templates "design\DESIGN-REFERENCES.template.md") (Join-Path $design "DESIGN-REFERENCES.md")
    Copy-Item (Join-Path $Templates "design\DESIGN-DECISIONS.template.md")  (Join-Path $design "DESIGN-DECISIONS.md")
    Copy-Item (Join-Path $Templates "design\PROJECT-DESIGN.template.md")    (Join-Path $design "DESIGN.md")
    Copy-Item (Join-Path $Templates "design\UI-SPEC.template.md")           (Join-Path $design "UI-SPEC.md")
    Write-Host "  [+] design/DESIGN-STANDARD.md" -ForegroundColor Green
    Write-Host "  [+] design/DESIGN-REFERENCES.md" -ForegroundColor Green
    Write-Host "  [+] design/DESIGN-DECISIONS.md" -ForegroundColor Green
    Write-Host "  [+] design/DESIGN.md" -ForegroundColor Green
    Write-Host "  [+] design/UI-SPEC.md" -ForegroundColor Green
}

Write-Host ""
Write-Host "  Done. Replace placeholders with your project info." -ForegroundColor Cyan
Write-Host "  Design & roadmap templates use <FILL>, <TBD>, <OPTIONAL>, <NOT-APPLICABLE> placeholders." -ForegroundColor DarkGray
Write-Host ""
