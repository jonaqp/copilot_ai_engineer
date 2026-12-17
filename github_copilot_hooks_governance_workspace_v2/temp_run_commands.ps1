# COMANDO 1: Verificación de Python
Write-Host "=== COMANDO 1: python --version ===" -ForegroundColor Cyan
python --version
$exitCode1 = $LASTEXITCODE
Write-Host "Código de salida: $exitCode1" -ForegroundColor Yellow
Write-Host ""

# COMANDO 2: Ejecutar el hook agentStop con JSON
Write-Host "=== COMANDO 2: hook_handler.py agentStop con stop_hook_active=false ===" -ForegroundColor Cyan
$json = '{"stop_hook_active": false}'
$json | python .github/hooks/scripts/hook_handler.py agentStop
$exitCode2 = $LASTEXITCODE
Write-Host "Código de salida: $exitCode2" -ForegroundColor Yellow
Write-Host ""

# Captura la salida JSON nuevamente para mostrar COMANDO 3
Write-Host "=== COMANDO 3: Salida JSON completa del comando anterior ===" -ForegroundColor Cyan
$json = '{"stop_hook_active": false}'
$fullOutput = $json | python .github/hooks/scripts/hook_handler.py agentStop
Write-Host "SALIDA JSON COMPLETA:"
Write-Host $fullOutput
$exitCode3 = $LASTEXITCODE
Write-Host "Código de salida: $exitCode3" -ForegroundColor Yellow
