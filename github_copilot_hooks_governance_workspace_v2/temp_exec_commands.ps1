Set-Location 'D:\bbva\HOLDING_JONATHAN\copilot_ai_engineer\github_copilot_hooks_governance_workspace_v2'

Write-Host "=== COMANDO 1: python --version ===" -ForegroundColor Cyan
python --version
Write-Host "LASTEXITCODE: $LASTEXITCODE" -ForegroundColor Yellow
Write-Host ""

Write-Host "=== COMANDO 2: Hook Handler ===" -ForegroundColor Cyan
$output = '{"stop_hook_active": false}' | python .github/hooks/scripts/hook_handler.py agentStop
Write-Host $output
Write-Host "LASTEXITCODE: $LASTEXITCODE" -ForegroundColor Yellow
Write-Host ""

Write-Host "=== COMANDO 3: JSON Output ===" -ForegroundColor Cyan
Write-Host "JSON Output:"
Write-Host $output
