# Copies the jcorn-flow skills to Claude Code (~/.claude/skills) and Antigravity (~/.agents/skills),
# and the handbook, laws and path rules to the method folder (~/.jcorn-flow).
# Usage (PowerShell, from this folder):   .\install.ps1
# Only Antigravity, other folder:         .\install.ps1 -Targets "$HOME\.gemini\config\skills"
# If PowerShell blocks the script:        powershell -ExecutionPolicy Bypass -File .\install.ps1
# ASCII only on purpose: Windows PowerShell 5.1 reads a .ps1 without BOM as ANSI.
param(
    [string[]]$Targets = @(
        (Join-Path $HOME '.claude\skills'),
        (Join-Path $HOME '.agents\skills')
    ),
    [string]$MethodFolder = (Join-Path $HOME '.jcorn-flow')
)

$source = Join-Path $PSScriptRoot 'skills'
foreach ($target in $Targets) {
    New-Item -ItemType Directory -Force -Path $target | Out-Null
    Get-ChildItem -Path $source -Directory | ForEach-Object {
        $dest = Join-Path $target $_.Name
        if (Test-Path $dest) { Remove-Item -Recurse -Force -Path $dest }
        Copy-Item -Recurse -Path $_.FullName -Destination $dest
        Write-Host "OK  $($_.Name)  ->  $dest"
    }
}

# Method folder: METHOD.md, laws/ and rules/ belong to the plugin and are refreshed on every install.
# dated-choices.md is yours: it is copied only if it does not exist yet.
New-Item -ItemType Directory -Force -Path $MethodFolder | Out-Null
Copy-Item -Force -Path (Join-Path $PSScriptRoot 'METHOD.md') -Destination $MethodFolder
foreach ($pair in @(@('laws', 'laws'), @('skills\flow-setup\templates\rules', 'rules'))) {
    $dest = Join-Path $MethodFolder $pair[1]
    if (Test-Path $dest) { Remove-Item -Recurse -Force -Path $dest }
    Copy-Item -Recurse -Path (Join-Path $PSScriptRoot $pair[0]) -Destination $dest
}
$choices = Join-Path $MethodFolder 'dated-choices.md'
if (-not (Test-Path $choices)) {
    Copy-Item -Path (Join-Path $PSScriptRoot 'skills\flow-setup\templates\dated-choices.md') -Destination $choices
}
Write-Host "OK  METHOD.md, laws, rules  ->  $MethodFolder"
Write-Host "Done. Start a new session and say: Set up jcorn-flow globally."
