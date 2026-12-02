import json
from XMLSerializer import XMLSerializer

with open("schedule.json", "r", encoding="utf-8") as f:
    data_parsed = json.load(f)

serialized_data = XMLSerializer(data_parsed).serialize()

with open("schedule.xml", "w", encoding="utf-8") as f:
    f.write(serialized_data)