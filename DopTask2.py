import json
import yaml

file = open("schedule.json", encoding='utf-8').read()
data = json.loads(file)
print(data)
serialized = yaml.safe_dump(data, allow_unicode=True, sort_keys=False)

print(serialized)
