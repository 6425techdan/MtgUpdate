<#
.SYNOPSIS
  Confirm the Steam Workshop subscription file SHA matches the repo MANIFEST.
#>
[CmdletBinding()]
param()

$ErrorActionPreference = 'Stop'
. (Join-Path $PSScriptRoot 'paths.ps1')

$targets = @(
    @{ Label = 'subscription'; Path = $WrexzSubscriptionJson },
    @{ Label = 'ref'; Path = $RefWorkshopJson }
)

$expected = $ExpectedSubscriptionSha256.ToUpperInvariant()
$ok = $true
foreach ($t in $targets) {
    if (-not (Test-Path $t.Path)) {
        Write-Host ("MISSING {0}: {1}" -f $t.Label, $t.Path)
        $ok = $false
        continue
    }
    $hash = (Get-FileHash -LiteralPath $t.Path -Algorithm SHA256).Hash.ToUpperInvariant()
    $match = ($hash -eq $expected)
    Write-Host ("{0}: {1} match={2}" -f $t.Label, $hash, $match)
    if (-not $match) { $ok = $false }
}

if (-not $ok) {
    Write-Error 'Subscription/ref hash check FAILED.'
    exit 1
}
Write-Host 'Subscription/ref hash intact (matches MANIFEST expected SHA).'
exit 0
