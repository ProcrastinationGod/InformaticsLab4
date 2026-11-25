from XMLSerializer import XMLSerializer
import json

json_data = open("schedule.json",encoding="utf-8").read()

data_parsed = json.loads(json_data)
# data_parsed = {"123" : [1,2,3,4,5]}
serialzed_data = XMLSerializer(data_parsed).serialize()

print(serialzed_data)