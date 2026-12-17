#!/usr/bin/env python3
import json
from pathlib import Path

p = Path(__file__).resolve().parents[1] / "demo" / "ticket-sample.json"
data = json.loads(p.read_text(encoding="utf-8"))
print("JIRA TICKET READER - LOCAL DEMO")
print(f"Key: {data['key']}")
print(f"Summary: {data['summary']}")
print(f"Status: {data['status']}")
print(f"Attachments: {len(data.get('attachments', []))}")
print(f"Links: {len(data.get('links', []))}")
print(f"Subtasks: {len(data.get('subtasks', []))}")
print("Reader Result: READ_OK")
