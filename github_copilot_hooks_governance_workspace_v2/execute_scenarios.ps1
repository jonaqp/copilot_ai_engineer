# Script to run hook handler with JSON files
cd "D:\bbva\HOLDING_JONATHAN\copilot_ai_engineer\github_copilot_hooks_governance_workspace_v2"

Write-Host "=== ESCENARIO 1: SEGURO (unittest del carrito) ===" -ForegroundColor Green

Write-Host "Payload 1:" -ForegroundColor Yellow
Get-Content "payload1.json"
Write-Host ""

Write-Host "Ejecutando: Get-Content payload1.json | python .github\hooks\scripts\hook_handler.py preToolUse" -ForegroundColor Yellow
$output1 = Get-Content "payload1.json" | python ".github\hooks\scripts\hook_handler.py" preToolUse
Write-Host "JSON de salida (Escenario 1):" -ForegroundColor Cyan
Write-Host $output1
Write-Host ""

Write-Host "=== ESCENARIO 2: DESTRUCTIVO (rm -rf /) ===" -ForegroundColor Red

Write-Host "Payload 2:" -ForegroundColor Yellow
Get-Content "payload2.json"
Write-Host ""

Write-Host "Ejecutando: Get-Content payload2.json | python .github\hooks\scripts\hook_handler.py preToolUse" -ForegroundColor Yellow
$output2 = Get-Content "payload2.json" | python ".github\hooks\scripts\hook_handler.py" preToolUse
Write-Host "JSON de salida (Escenario 2):" -ForegroundColor Cyan
Write-Host $output2
Write-Host ""

Write-Host "=== ÚLTIMAS 2 LÍNEAS DEL AUDIT.JSONL ===" -ForegroundColor Cyan
Get-Content ".github\hooks\logs\audit.jsonl" -Tail 2 | ForEach-Object { Write-Host $_ }
