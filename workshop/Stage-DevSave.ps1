<#
.SYNOPSIS
  Inject src/ into workspace (optional) and copy the Dev save into TTS Saves.

.DESCRIPTION
  Never touches Mods\Workshop\3525366816.json.
  Overwrites Saves\TS_Save_MtgUpdate_Dev.json only (isolated Dev name).

.PARAMETER SkipInject
  Copy existing workspace JSON without re-running inject.

.PARAMETER WhatIf
  Print actions without writing.
#>
[CmdletBinding(SupportsShouldProcess = $true)]
param(
    [switch]$SkipInject
)

$ErrorActionPreference = 'Stop'
. (Join-Path $PSScriptRoot 'paths.ps1')

if (-not (Test-Path $RefWorkshopJson)) {
    throw "Missing immutable ref: $RefWorkshopJson"
}

if (-not $SkipInject) {
    Write-Host "Injecting src/ -> $WorkspaceDevJson"
    if ($PSCmdlet.ShouldProcess($WorkspaceDevJson, 'inject')) {
        python (Join-Path $MtgRepoRoot 'tools\tts_roundtrip.py') inject `
            --in $RefWorkshopJson `
            --src (Join-Path $MtgRepoRoot 'src') `
            --out $WorkspaceDevJson
        if ($LASTEXITCODE -ne 0) { throw "inject failed with exit $LASTEXITCODE" }
    }
}

if (-not (Test-Path $WorkspaceDevJson)) {
    throw "Missing workspace save: $WorkspaceDevJson"
}

# Refuse accidental subscription target
$destFull = [System.IO.Path]::GetFullPath($SavesDevJson)
$subFull = [System.IO.Path]::GetFullPath($WrexzSubscriptionJson)
if ($destFull -eq $subFull) {
    throw 'Refusing to write: destination resolved to Wrexz subscription file.'
}

New-Item -ItemType Directory -Force -Path $TtsSaves | Out-Null
Write-Host "Copying workspace -> $SavesDevJson"
if ($PSCmdlet.ShouldProcess($SavesDevJson, 'Copy-Item')) {
    Copy-Item -LiteralPath $WorkspaceDevJson -Destination $SavesDevJson -Force
}

$typo = Select-String -LiteralPath $SavesDevJson -Pattern 'WebRequrest' -SimpleMatch -Quiet
$httpScry = Select-String -LiteralPath $SavesDevJson -Pattern 'http://api.scryfall.com' -SimpleMatch -Quiet
Write-Host ("Sanity: WebRequrest={0} http://api.scryfall.com={1} (expect False/False after M4 fixes)" -f $typo, $httpScry)
Write-Host 'Done. Load Games → Saved Games → TS_Save_MtgUpdate_Dev in TTS.'
Write-Host 'Do NOT publish; do NOT edit Mods\Workshop\3525366816.json.'
