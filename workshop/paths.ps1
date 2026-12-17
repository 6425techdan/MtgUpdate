# Resolves TTS / Steam / repo paths for MtgUpdate staging helpers.
# Dot-source: . .\workshop\paths.ps1

$ErrorActionPreference = 'Stop'

function Get-MtgRepoRoot {
    if ($PSScriptRoot) {
        return (Resolve-Path (Join-Path $PSScriptRoot '..')).Path
    }
    return (Get-Location).Path
}

function Get-TtsUserRoot {
    $candidates = @(
        (Join-Path $env:USERPROFILE 'Documents\My Games\Tabletop Simulator'),
        (Join-Path $env:USERPROFILE 'OneDrive\Documents\My Games\Tabletop Simulator')
    )
    Get-ChildItem (Join-Path $env:USERPROFILE 'OneDrive*') -Directory -ErrorAction SilentlyContinue | ForEach-Object {
        $candidates += (Join-Path $_.FullName 'Documents\My Games\Tabletop Simulator')
    }
    foreach ($c in $candidates) {
        if (Test-Path $c) { return $c }
    }
    return $candidates[0]
}

$script:MtgRepoRoot = Get-MtgRepoRoot
$script:TtsUserRoot = Get-TtsUserRoot
$script:TtsSaves = Join-Path $TtsUserRoot 'Saves'
$script:TtsWorkshop = Join-Path $TtsUserRoot 'Mods\Workshop'
$script:WrexzWorkshopId = '3525366816'
$script:WrexzSubscriptionJson = Join-Path $TtsWorkshop "$WrexzWorkshopId.json"
$script:RefWorkshopJson = Join-Path $MtgRepoRoot "refs\workshop\$WrexzWorkshopId.json"
$script:WorkspaceDevJson = Join-Path $MtgRepoRoot 'workspace\TS_Save_MtgUpdate_Dev.json'
$script:SavesDevJson = Join-Path $TtsSaves 'TS_Save_MtgUpdate_Dev.json'
$script:WorkshopStagingDir = Join-Path $MtgRepoRoot 'workshop\staging'
$script:IndependentCandidateName = 'MtgUpdate_Independent_Candidate.json'
$script:ExpectedSubscriptionSha256 = 'B7728FF2405ADF8C9C54400D3868ABD94190B9FEBABFDAFDBD473D1DE3890E89'
$script:TtsInstall = 'G:\SteamLibrary\steamapps\common\Tabletop Simulator'

function Show-MtgPaths {
    [pscustomobject]@{
        RepoRoot              = $MtgRepoRoot
        TtsUserRoot           = $TtsUserRoot
        TtsSaves              = $TtsSaves
        TtsWorkshop           = $TtsWorkshop
        WrexzSubscriptionJson = $WrexzSubscriptionJson
        RefWorkshopJson       = $RefWorkshopJson
        WorkspaceDevJson      = $WorkspaceDevJson
        SavesDevJson          = $SavesDevJson
        WorkshopStagingDir    = $WorkshopStagingDir
        TtsInstall            = $TtsInstall
    } | Format-List
}
