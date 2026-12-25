param(
    [string]$ProjectRoot = $env:GEONORMML_HOME,
    [string]$LockDir = $env:TEMP,
    [string]$PythonExe = 'python'
)
$ErrorActionPreference = 'Stop'
if (-not $ProjectRoot) { throw 'Set -ProjectRoot or GEONORMML_HOME to the local GeoNormML artifacts directory.' }
if (-not $LockDir) { $LockDir = [IO.Path]::GetTempPath() }
$env:PYTHONDONTWRITEBYTECODE = '1'
$env:OMP_NUM_THREADS = '1'
$env:OPENBLAS_NUM_THREADS = '1'
$env:MKL_NUM_THREADS = '1'
$env:NUMEXPR_NUM_THREADS = '1'
$slots = @()
try {
    while ($slots.Count -eq 0) {
        foreach ($index in 0..1) {
            try {
                $slots += [IO.File]::Open((Join-Path $LockDir "geonormml-build-slot-$index.lock"), 'OpenOrCreate', 'ReadWrite', 'None')
            } catch [IO.IOException] { }
        }
        if ($slots.Count -eq 0) { Start-Sleep -Seconds 1 }
    }
    $workers = $slots.Count
    $logRoot = Join-Path $ProjectRoot 'Reports\ExpandedRuns'
    New-Item -ItemType Directory -Path $logRoot -Force | Out-Null
    $log = Join-Path $logRoot ('2026-10-27-' + [guid]::NewGuid().ToString('N') + '.log')
    $prevDir = Join-Path $ProjectRoot 'CandidateModels\profiles_nested_v3_20261026'
    $outDir = Join-Path $ProjectRoot 'CandidateModels\expanded_nested_v4_20261027'
    Write-Output "Workers: $workers; log: $log"
    & $PythonExe scripts/train_expanded_generation.py --previous $prevDir --output $outDir --workers $workers *> $log
    if ($LASTEXITCODE -ne 0) { throw "Expanded training failed; inspect $log" }
    Write-Output 'Expanded comparison completed'
} finally {
    foreach ($slot in $slots) { $slot.Dispose() }
}
