$ErrorActionPreference = 'Stop'
Write-Host "Starting verification: creating venv, installing deps and running tests"
if (-not (Test-Path .venv)) {
    python -m venv .venv
}
. .\.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
pytest -q
if ($LASTEXITCODE -eq 0) { Write-Host "ALL TESTS PASSED"; exit 0 } else { Write-Host "SOME TESTS FAILED"; exit $LASTEXITCODE }
