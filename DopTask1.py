from JSONParser import JSONParser
from YAMLSerializer import YAMLSerializer

with open("schedule.json", "r", encoding="utf-8") as f:
    json_file = f.read()

parsed_json_file = JSONParser(json_file).parse()
serialized_to_YAML = YAMLSerializer(parsed_json_file).serialize()

with open("schedule_self.yaml", "w", encoding="utf-8") as f:
    f.write(serialized_to_YAML)