import json
from pathlib import Path
def _get_memory_dir(agent):
    base = Path('backend') / 'memory' / f'agent_{agent.id}'
    base.mkdir(parents=True, exist_ok=True)
    return base
def append_recent(agent, messages):
    path = _get_memory_dir(agent) / 'recent.json'
    data = []
    if path.exists():
        try:
            data = json.loads(path.read_text())
        except json.JSONDecodeError:
            data = []
    data.extend(messages)
    data = data[-20:]
    path.write_text(json.dumps(data, ensure_ascii=False, indent=2))
def get_recent_messages(agent, limit=5):
    path = _get_memory_dir(agent) / 'recent.json'
    if path.exists():
        try:
            data = json.loads(path.read_text())
            return data[-limit:]
        except json.JSONDecodeError:
            return []
    return []
