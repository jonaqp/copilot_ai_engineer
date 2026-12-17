# Script PowerShell para ejecutar 6 pasos en orden
cd "D:\bbva\HOLDING_JONATHAN\copilot_ai_engineer\github_copilot_hooks_governance_workspace_v2"

Write-Host "================== PASO 1 ==================" -ForegroundColor Green
python -c "import subprocess,json,sys; p=subprocess.run([sys.executable,'.github/hooks/scripts/hook_handler.py','preToolUse'],input=json.dumps({'sessionId':'demo-lab','timestamp':1,'cwd':'.','toolName':'edit','toolArgs':{'path':'demo_cart/cart.py','content':'def item_count...'}}),text=True,capture_output=True); print('STDOUT:',p.stdout); print('STDERR:',p.stderr); print('RC:',p.returncode)"
Write-Host "PASO 1 completado" -ForegroundColor Yellow
Start-Sleep -Seconds 1

Write-Host "================== PASO 2 ==================" -ForegroundColor Green
python -c "import subprocess,json,sys; p=subprocess.run([sys.executable,'.github/hooks/scripts/hook_handler.py','postToolUse'],input=json.dumps({'sessionId':'demo-lab','timestamp':2,'cwd':'.','toolName':'edit','toolArgs':{'path':'demo_cart/cart.py'},'toolResult':{'resultType':'success'}}),text=True,capture_output=True); print('STDOUT:',p.stdout); print('STDERR:',p.stderr); print('RC:',p.returncode)"
Write-Host "PASO 2 completado" -ForegroundColor Yellow
Start-Sleep -Seconds 1

Write-Host "================== PASO 3 ==================" -ForegroundColor Green
python -m unittest discover -s demo_cart -p "test_*.py" -v
Write-Host "PASO 3 completado" -ForegroundColor Yellow
Start-Sleep -Seconds 1

Write-Host "================== PASO 4 ==================" -ForegroundColor Green
python -c "import subprocess,json,sys; p=subprocess.run([sys.executable,'.github/hooks/scripts/hook_handler.py','agentStop'],input=json.dumps({'sessionId':'demo-lab','timestamp':3,'cwd':'.','transcriptPath':'demo','stopReason':'end_turn','stop_hook_active':False}),text=True,capture_output=True); print('STDOUT:',p.stdout); print('STDERR:',p.stderr); print('RC:',p.returncode)"
Write-Host "PASO 4 completado" -ForegroundColor Yellow
Start-Sleep -Seconds 1

Write-Host "================== PASO 5 ==================" -ForegroundColor Green
python scripts/validate_workspace.py
Write-Host "PASO 5 completado" -ForegroundColor Yellow
Start-Sleep -Seconds 1

Write-Host "================== PASO 6 ==================" -ForegroundColor Green
python -c "from pathlib import Path; lines=Path('.github/hooks/logs/audit.jsonl').read_text(encoding='utf-8').splitlines(); [print(l) for l in lines[-15:]]"
Write-Host "PASO 6 completado" -ForegroundColor Yellow

Write-Host "================== TODOS LOS PASOS COMPLETADOS ==================" -ForegroundColor Cyan
