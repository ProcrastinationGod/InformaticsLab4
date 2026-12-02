import json
import yaml

with open("schedule.json", "r", encoding="utf-8") as f:
    data = json.load(f)

serialized = yaml.safe_dump(data, allow_unicode=True, sort_keys=False)

with open("schedule_lib.yaml", "w", encoding="utf-8") as f:
    f.write(serialized)