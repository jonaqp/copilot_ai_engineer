cd "D:\bbva\HOLDING_JONATHAN\copilot_ai_engineer\github_copilot_hooks_governance_workspace_v2"

Write-Host "VERIFICACIÓN INICIAL:" -ForegroundColor Cyan
Get-Location
Write-Host ""

Write-Host "================== PASO 1 ==================" -ForegroundColor Green
'{"sessionId":"demo-lab","timestamp":1,"cwd":".","toolName":"edit","toolArgs":{"path":"demo_cart/cart.py","content":"def item_count..."}}' | python .github/hooks/scripts/hook_handler.py preToolUse
Write-Host "PASO1_EXIT_CODE: $LASTEXITCODE"
Write-Host ""

Write-Host "================== PASO 2 ==================" -ForegroundColor Green
'{"sessionId":"demo-lab","timestamp":2,"cwd":".","toolName":"edit","toolArgs":{"path":"demo_cart/cart.py"},"toolResult":{"resultType":"success"}}' | python .github/hooks/scripts/hook_handler.py postToolUse
Write-Host "PASO2_EXIT_CODE: $LASTEXITCODE"
Write-Host ""

Write-Host "================== PASO 3 ==================" -ForegroundColor Green
python -m unittest discover -s demo_cart -p "test_*.py" -v
Write-Host "PASO3_EXIT_CODE: $LASTEXITCODE"
Write-Host ""

Write-Host "================== PASO 4 ==================" -ForegroundColor Green
'{"sessionId":"demo-lab","timestamp":3,"cwd":".","transcriptPath":"demo","stopReason":"end_turn","stop_hook_active":false}' | python .github/hooks/scripts/hook_handler.py agentStop
Write-Host "PASO4_EXIT_CODE: $LASTEXITCODE"
Write-Host ""

Write-Host "================== PASO 5 ==================" -ForegroundColor Green
python scripts/validate_workspace.py
Write-Host "PASO5_EXIT_CODE: $LASTEXITCODE"
Write-Host ""

Write-Host "================== PASO 6 ==================" -ForegroundColor Green
Get-Content .github/hooks/logs/audit.jsonl -Tail 6
Write-Host "PASO6_EXIT_CODE: $LASTEXITCODE"
Write-Host ""
