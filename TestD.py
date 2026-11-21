from YAMLSerializer import YAMLSerializer

json_object = {"thing" : ["stuff", 123, [4,5,6]]}

print(YAMLSerializer(json_object).serialize())