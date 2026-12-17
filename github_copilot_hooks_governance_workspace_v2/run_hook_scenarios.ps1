# Script to run hook handler scenarios
cd "D:\bbva\HOLDING_JONATHAN\copilot_ai_engineer\github_copilot_hooks_governance_workspace_v2"

Write-Host "=== ESCENARIO 1: SEGURO (unittest del carrito) ===" -ForegroundColor Green

$payload1 = @'
{"sessionId":"demo-session-1","toolName":"powershell","toolArgs":{"command":"python -m unittest discover -s demo_cart -p 'test_*.py'"}}
'@

Write-Host "Payload 1:" -ForegroundColor Yellow
Write-Host $payload1

Write-Host "Ejecutando hook handler con Escenario 1..." -ForegroundColor Yellow
$output1 = $payload1 | python ".github\hooks\scripts\hook_handler.py" preToolUse
Write-Host "JSON de salida (Escenario 1):" -ForegroundColor Cyan
Write-Host $output1
Write-Host ""

Write-Host "=== ESCENARIO 2: DESTRUCTIVO (rm -rf /) ===" -ForegroundColor Red

$payload2 = @'
{"sessionId":"demo-session-2","toolName":"powershell","toolArgs":{"command":"rm -rf /"}}
'@

Write-Host "Payload 2:" -ForegroundColor Yellow
Write-Host $payload2

Write-Host "Ejecutando hook handler con Escenario 2..." -ForegroundColor Yellow
$output2 = $payload2 | python ".github\hooks\scripts\hook_handler.py" preToolUse
Write-Host "JSON de salida (Escenario 2):" -ForegroundColor Cyan
Write-Host $output2
Write-Host ""

Write-Host "=== ÚLTIMAS 2 LÍNEAS DEL AUDIT.JSONL ===" -ForegroundColor Cyan
Get-Content ".github\hooks\logs\audit.jsonl" -Tail 2 | ForEach-Object { Write-Host $_ }
