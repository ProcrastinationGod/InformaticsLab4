from JSONParcer import JSONParcer
from YAMLSerializer import YAMLSerializer


def print_lines():
    print("-"*20)


data_1 = open('schedule.json', encoding='utf-8').read()

print_lines()
data_1_parsed = JSONParcer(data_1).parse()
print(data_1_parsed)
print_lines()
print(JSONParcer("{}").parse())
print_lines()

data = open("test.json", encoding="utf-8").read()
parsed_data = JSONParcer(data).parse()

print(YAMLSerializer(parsed_data).serialize())
print_lines()

serialized_data_1 = YAMLSerializer(data_1_parsed).serialize()
print(serialized_data_1)