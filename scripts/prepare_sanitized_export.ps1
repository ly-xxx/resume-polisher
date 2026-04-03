param(
    [string]$DestinationRoot = "",
    [string]$ExportName = "",
    [string[]]$AdditionalForbiddenRegex = @(),
    [switch]$SkipZip
)

Set-StrictMode -Version Latest
$ErrorActionPreference = "Stop"

function Write-Section {
    param([string]$Message)
    Write-Host ""
    Write-Host "== $Message =="
}

function Test-Command {
    param([string]$Name)
    return $null -ne (Get-Command $Name -ErrorAction SilentlyContinue)
}

function Find-ForbiddenMatches {
    param(
        [string]$RootPath,
        [string[]]$Patterns
    )

    $results = @()
    $scanExcludeRelativePaths = @(
        "docs/publish.md",
        "scripts/prepare_sanitized_export.ps1"
    )
    foreach ($pattern in $Patterns) {
        if (Test-Command "rg") {
            Push-Location $RootPath
            try {
                $lines = & rg -n --hidden `
                    -g '!**/.git/**' `
                    -g '!**/docs/publish.md' `
                    -g '!**/scripts/prepare_sanitized_export.ps1' `
                    -P $pattern . 2>$null
            }
            finally {
                Pop-Location
            }
            if ($LASTEXITCODE -eq 0 -and $lines) {
                foreach ($line in $lines) {
                    $results += [pscustomobject]@{
                        Pattern = $pattern
                        Match   = $line
                    }
                }
            }
            continue
        }

        $matches = Get-ChildItem -LiteralPath $RootPath -Recurse -File -Force |
            Where-Object {
                $relativePath = $_.FullName.Substring($RootPath.Length).TrimStart('\').Replace('\', '/')
                $scanExcludeRelativePaths -notcontains $relativePath
            } |
            Select-String -Pattern $pattern -AllMatches -ErrorAction SilentlyContinue
        foreach ($match in $matches) {
            $results += [pscustomobject]@{
                Pattern = $pattern
                Match   = "{0}:{1}:{2}" -f $match.Path, $match.LineNumber, $match.Line.Trim()
            }
        }
    }

    return $results
}

$repoRoot = (Resolve-Path (Join-Path $PSScriptRoot "..")).Path
$timestamp = Get-Date -Format "yyyy-MM-dd_HHmmss"

if (-not $DestinationRoot) {
    $DestinationRoot = Split-Path -Parent $repoRoot
}

if (-not $ExportName) {
    $ExportName = "multi-agent-interview-framework_publish_ready_$timestamp"
}

$exportRoot = Join-Path $DestinationRoot $ExportName
$zipPath = "$exportRoot.zip"

if (Test-Path -LiteralPath $exportRoot) {
    throw "Export directory already exists: $exportRoot"
}

if ((-not $SkipZip) -and (Test-Path -LiteralPath $zipPath)) {
    throw "Export zip already exists: $zipPath"
}

$excludeTopLevel = @(
    ".git",
    ".venv",
    "__pycache__",
    ".pytest_cache",
    ".mypy_cache",
    "build",
    "dist"
)

$removePatterns = @(
    "*.pyc",
    "*.pyo"
)

$forbiddenRegex = @(
    "file://",
    "[A-Za-z]:\\\\Users\\\\",
    "Documents\\\\",
    "mywork/",
    "resume-zh_CN_",
    "@gmail\\.com",
    "@qq\\.com",
    "@163\\.com",
    "@outlook\\.com",
    "@hotmail\\.com",
    "@edu\\.cn"
) + $AdditionalForbiddenRegex

Write-Section "Preparing export directory"
New-Item -ItemType Directory -Force -Path $exportRoot | Out-Null

Get-ChildItem -LiteralPath $repoRoot -Force | ForEach-Object {
    if ($excludeTopLevel -contains $_.Name) {
        return
    }
    Copy-Item -LiteralPath $_.FullName -Destination $exportRoot -Recurse -Force
}

Write-Section "Removing cache artifacts"
foreach ($pattern in $removePatterns) {
    Get-ChildItem -LiteralPath $exportRoot -Recurse -File -Filter $pattern -Force -ErrorAction SilentlyContinue |
        Remove-Item -Force
}

Write-Section "Scanning export for privacy markers"
$matches = @(Find-ForbiddenMatches -RootPath $exportRoot -Patterns $forbiddenRegex)
if ($matches.Count -gt 0) {
    $matches | Select-Object -First 50 | ForEach-Object {
        Write-Host "[pattern] $($_.Pattern)"
        Write-Host "  $($_.Match)"
    }
    throw "Sanitization scan failed. Review the matches above and clean the working repository before publishing."
}

Write-Section "Writing release manifest"
$manifest = @(
    "# Release Manifest",
    "",
    "Generated: $timestamp",
    "Source type: sanitized export from local working repository",
    "Recommended active prompt: prompts/roles_v16.md",
    "Legacy material: archive/legacy/",
    "Publish guidance: docs/publish.md"
)
Set-Content -LiteralPath (Join-Path $exportRoot "RELEASE_MANIFEST.txt") -Value $manifest -Encoding UTF8

if (-not $SkipZip) {
    Write-Section "Creating zip package"
    Compress-Archive -Path (Join-Path $exportRoot "*") -DestinationPath $zipPath -Force
}

Write-Section "Done"
Write-Host "Export directory: $exportRoot"
if (-not $SkipZip) {
    Write-Host "Zip package:      $zipPath"
}
Write-Host "Next step: inspect the export, then initialize a brand-new git repository inside it."
