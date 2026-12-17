#!/usr/bin/env python3
"""
Script para ejecutar los 6 pasos - versión directa sin anidamiento
"""
import subprocess
import json
import sys
import os
from pathlib import Path

# Cambiar al directorio correcto
os.chdir(r"D:\bbva\HOLDING_JONATHAN\copilot_ai_engineer\github_copilot_hooks_governance_workspace_v2")

print("=" * 80)
print("INICIANDO EJECUCIÓN DE 6 PASOS EN ORDEN")
print("=" * 80)
print(f"Directorio actual: {os.getcwd()}\n")

# ============ PASO 1 ============
print("\n" + "=" * 80)
print("PASO 1: python ... hook_handler.py preToolUse")
print("=" * 80)
json_input_1 = json.dumps({
    'sessionId': 'demo-lab',
    'timestamp': 1,
    'cwd': '.',
    'toolName': 'edit',
    'toolArgs': {'path': 'demo_cart/cart.py', 'content': 'def item_count...'}
})
p1 = subprocess.run(
    [sys.executable, '.github/hooks/scripts/hook_handler.py', 'preToolUse'],
    input=json_input_1,
    capture_output=True,
    text=True
)
print(f"STDOUT: {p1.stdout}")
print(f"STDERR: {p1.stderr}")
print(f"RC: {p1.returncode}")

# ============ PASO 2 ============
print("\n" + "=" * 80)
print("PASO 2: python ... hook_handler.py postToolUse")
print("=" * 80)
json_input_2 = json.dumps({
    'sessionId': 'demo-lab',
    'timestamp': 2,
    'cwd': '.',
    'toolName': 'edit',
    'toolArgs': {'path': 'demo_cart/cart.py'},
    'toolResult': {'resultType': 'success'}
})
p2 = subprocess.run(
    [sys.executable, '.github/hooks/scripts/hook_handler.py', 'postToolUse'],
    input=json_input_2,
    capture_output=True,
    text=True
)
print(f"STDOUT: {p2.stdout}")
print(f"STDERR: {p2.stderr}")
print(f"RC: {p2.returncode}")

# ============ PASO 3 ============
print("\n" + "=" * 80)
print("PASO 3: python -m unittest discover -s demo_cart -p test_*.py -v")
print("=" * 80)
p3 = subprocess.run(
    [sys.executable, '-m', 'unittest', 'discover', '-s', 'demo_cart', '-p', 'test_*.py', '-v'],
    capture_output=True,
    text=True
)
print(f"STDOUT:\n{p3.stdout}")
if p3.stderr:
    print(f"STDERR:\n{p3.stderr}")
print(f"RC: {p3.returncode}")

# ============ PASO 4 ============
print("\n" + "=" * 80)
print("PASO 4: python ... hook_handler.py agentStop")
print("=" * 80)
json_input_4 = json.dumps({
    'sessionId': 'demo-lab',
    'timestamp': 3,
    'cwd': '.',
    'transcriptPath': 'demo',
    'stopReason': 'end_turn',
    'stop_hook_active': False
})
p4 = subprocess.run(
    [sys.executable, '.github/hooks/scripts/hook_handler.py', 'agentStop'],
    input=json_input_4,
    capture_output=True,
    text=True
)
print(f"STDOUT: {p4.stdout}")
print(f"STDERR: {p4.stderr}")
print(f"RC: {p4.returncode}")

# ============ PASO 5 ============
print("\n" + "=" * 80)
print("PASO 5: python scripts/validate_workspace.py")
print("=" * 80)
p5 = subprocess.run(
    [sys.executable, 'scripts/validate_workspace.py'],
    capture_output=True,
    text=True
)
print(f"STDOUT:\n{p5.stdout}")
if p5.stderr:
    print(f"STDERR:\n{p5.stderr}")
print(f"RC: {p5.returncode}")

# ============ PASO 6 ============
print("\n" + "=" * 80)
print("PASO 6: python -c 'from pathlib import Path; ...'")
print("=" * 80)
try:
    audit_file = Path('.github/hooks/logs/audit.jsonl')
    if audit_file.exists():
        lines = audit_file.read_text(encoding='utf-8').splitlines()
        print(f"Total de líneas en audit.jsonl: {len(lines)}")
        print("\nÚltimas 15 líneas:")
        for i, line in enumerate(lines[-15:], 1):
            print(line)
        print(f"\nRC: 0")
    else:
        print(f"Archivo no encontrado: {audit_file}")
        print(f"RC: 1")
except Exception as e:
    print(f"Error: {e}")
    print(f"RC: 1")

print("\n" + "=" * 80)
print("TODOS LOS PASOS COMPLETADOS")
print("=" * 80)
