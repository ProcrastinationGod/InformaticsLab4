from YAMLSerializer import YAMLSerializer

# json_object = {"lol" : {"firstthing" : 12}, "thing" : ["stuff", 123, [4,5,6]]}
# json_object = [1, 2, 3]
json_object = {"object1" : {"key1" : "value1", "key2" : "value2"}}
print(YAMLSerializer(json_object, DEBUG=True).serialize())