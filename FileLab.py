from JSONParcer import JSONParcer
from YAMLSerializer import YAMLSerializer


def print_lines():
    print("-"*20)


data = open('schedule.json', encoding='utf-8').read()

print_lines()
print(JSONParcer(data).parse())
print_lines()
print(JSONParcer("{}").parse())
print_lines()

data = open("test.json", encoding="utf-8").read()
parsed_data = JSONParcer(data).parse()

print(YAMLSerializer(parsed_data).serialize())