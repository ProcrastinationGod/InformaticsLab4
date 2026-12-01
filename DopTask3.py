from XMLSerializer import XMLSerializer
import json

json_data = open("schedule.json",encoding="utf-8").read()

data_parsed = json.loads(json_data)

serialzed_data = XMLSerializer(data_parsed).serialize()

print(serialzed_data)