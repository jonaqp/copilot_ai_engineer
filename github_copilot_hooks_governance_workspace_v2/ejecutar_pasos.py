#!/usr/bin/env python3
"""
Script para ejecutar los 6 pasos en orden, reportando salida completa
"""
import subprocess
import json
import sys
import os
from pathlib import Path

# Cambiar al directorio correcto
os.chdir(r"D:\bbva\HOLDING_JONATHAN\copilot_ai_engineer\github_copilot_hooks_governance_workspace_v2")

print("=" * 60)
print("INICIANDO EJECUCIÓN DE 6 PASOS")
print("=" * 60)
print(f"Directorio actual: {os.getcwd()}\n")

# ============ PASO 1 ============
print("\n" + "=" * 60)
print("PASO 1: preToolUse")
print("=" * 60)
p = subprocess.run(
    [sys.executable, '-c', 
     "import subprocess,json,sys; p=subprocess.run([sys.executable,'.github/hooks/scripts/hook_handler.py','preToolUse'],input=json.dumps({'sessionId':'demo-lab','timestamp':1,'cwd':'.','toolName':'edit','toolArgs':{'path':'demo_cart/cart.py','content':'def item_count...'}}),text=True,capture_output=True); print('STDOUT:',p.stdout); print('STDERR:',p.stderr); print('RC:',p.returncode)"],
    capture_output=True,
    text=True
)
print(p.stdout)
if p.stderr:
    print("STDERR:", p.stderr)
print(f"Return Code: {p.returncode}")

# ============ PASO 2 ============
print("\n" + "=" * 60)
print("PASO 2: postToolUse")
print("=" * 60)
p = subprocess.run(
    [sys.executable, '-c',
     "import subprocess,json,sys; p=subprocess.run([sys.executable,'.github/hooks/scripts/hook_handler.py','postToolUse'],input=json.dumps({'sessionId':'demo-lab','timestamp':2,'cwd':'.','toolName':'edit','toolArgs':{'path':'demo_cart/cart.py'},'toolResult':{'resultType':'success'}}),text=True,capture_output=True); print('STDOUT:',p.stdout); print('STDERR:',p.stderr); print('RC:',p.returncode)"],
    capture_output=True,
    text=True
)
print(p.stdout)
if p.stderr:
    print("STDERR:", p.stderr)
print(f"Return Code: {p.returncode}")

# ============ PASO 3 ============
print("\n" + "=" * 60)
print("PASO 3: unittest discover")
print("=" * 60)
p = subprocess.run(
    [sys.executable, '-m', 'unittest', 'discover', '-s', 'demo_cart', '-p', 'test_*.py', '-v'],
    capture_output=True,
    text=True
)
print("STDOUT:")
print(p.stdout)
if p.stderr:
    print("STDERR:")
    print(p.stderr)
print(f"Return Code: {p.returncode}")

# ============ PASO 4 ============
print("\n" + "=" * 60)
print("PASO 4: agentStop")
print("=" * 60)
p = subprocess.run(
    [sys.executable, '-c',
     "import subprocess,json,sys; p=subprocess.run([sys.executable,'.github/hooks/scripts/hook_handler.py','agentStop'],input=json.dumps({'sessionId':'demo-lab','timestamp':3,'cwd':'.','transcriptPath':'demo','stopReason':'end_turn','stop_hook_active':False}),text=True,capture_output=True); print('STDOUT:',p.stdout); print('STDERR:',p.stderr); print('RC:',p.returncode)"],
    capture_output=True,
    text=True
)
print(p.stdout)
if p.stderr:
    print("STDERR:", p.stderr)
print(f"Return Code: {p.returncode}")

# ============ PASO 5 ============
print("\n" + "=" * 60)
print("PASO 5: validate_workspace.py")
print("=" * 60)
p = subprocess.run(
    [sys.executable, 'scripts/validate_workspace.py'],
    capture_output=True,
    text=True
)
print("STDOUT:")
print(p.stdout)
if p.stderr:
    print("STDERR:")
    print(p.stderr)
print(f"Return Code: {p.returncode}")

# ============ PASO 6 ============
print("\n" + "=" * 60)
print("PASO 6: Leer últimas 15 líneas del audit.jsonl")
print("=" * 60)
try:
    audit_file = Path('.github/hooks/logs/audit.jsonl')
    if audit_file.exists():
        lines = audit_file.read_text(encoding='utf-8').splitlines()
        print(f"Total de líneas en audit.jsonl: {len(lines)}")
        print("\nÚltimas 15 líneas:")
        for line in lines[-15:]:
            print(line)
        print(f"\nReturn Code: 0")
    else:
        print(f"Archivo no encontrado: {audit_file}")
        print(f"Return Code: 1")
except Exception as e:
    print(f"Error: {e}")
    print(f"Return Code: 1")

print("\n" + "=" * 60)
print("TODOS LOS PASOS COMPLETADOS")
print("=" * 60)
