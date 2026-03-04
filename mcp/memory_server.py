"""
Memory MCP: Stores audit results and facts for future runs.
"""
import json
import os

MEMORY_PATH = 'data/audit_memory.json'

def store_fact(fact):
    if os.path.exists(MEMORY_PATH):
        with open(MEMORY_PATH, 'r') as f:
            memory = json.load(f)
    else:
        memory = []
    memory.append(fact)
    with open(MEMORY_PATH, 'w') as f:
        json.dump(memory, f, indent=2)

def get_facts():
    if os.path.exists(MEMORY_PATH):
        with open(MEMORY_PATH, 'r') as f:
            return json.load(f)
    return []
