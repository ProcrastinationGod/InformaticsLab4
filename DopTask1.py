from JSONParser import JSONParser
from YAMLSerializer import YAMLSerializer

json_file = open("schedule.json", encoding='utf-8').read()

parsed_json_file = JSONParser(json_file).parse()
serialized_to_YAML = YAMLSerializer(parsed_json_file).serialize()

print(serialized_to_YAML)