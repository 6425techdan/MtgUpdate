<#
.SYNOPSIS
  Stage an injected save under workshop/staging/ with a non-subscription name.

.DESCRIPTION
  Does NOT write into Mods\Workshop\. Does NOT publish to Steam.
  Use a distinct filename until Dan owns a real Workshop ID (M6).
#>
[CmdletBinding(SupportsShouldProcess = $true)]
param(
    [string]$Source = '',
    [string]$Name = ''
)

$ErrorActionPreference = 'Stop'
. (Join-Path $PSScriptRoot 'paths.ps1')

if (-not $Source) { $Source = $WorkspaceDevJson }
if (-not $Name) { $Name = $IndependentCandidateName }

if (-not (Test-Path $Source)) {
    throw "Missing source save: $Source — run Stage-DevSave.ps1 or inject first."
}

$dest = Join-Path $WorkshopStagingDir $Name
$subFull = [System.IO.Path]::GetFullPath($WrexzSubscriptionJson)
$destFull = [System.IO.Path]::GetFullPath($dest)
if ($destFull -eq $subFull -or $Name -eq "$WrexzWorkshopId.json") {
    throw 'Refusing to stage with Wrexz subscription filename/path.'
}

New-Item -ItemType Directory -Force -Path $WorkshopStagingDir | Out-Null
Write-Host "Staging candidate -> $dest"
if ($PSCmdlet.ShouldProcess($dest, 'Copy-Item')) {
    Copy-Item -LiteralPath $Source -Destination $dest -Force
}

Write-Host 'Staged locally only. Upload requires Dan + in-game Workshop Upload (M6).'
