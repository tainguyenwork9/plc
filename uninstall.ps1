param([Parameter(ValueFromRemainingArguments = $true)][string[]]$InstallerArgs)
$script = Join-Path $PSScriptRoot 'skills/project-lifecycle/scripts/plc.py'
$python = Get-Command python -ErrorAction SilentlyContinue
if (-not $python) { $python = Get-Command python3 -ErrorAction SilentlyContinue }
if (-not $python) { Write-Error 'Python 3.11+ is required'; exit 2 }
& $python.Source $script uninstall @InstallerArgs
exit $LASTEXITCODE
