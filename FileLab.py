def print_lines():
    print("-"*20)

from JSONParcer import JSONParcer

data = open('schedule.json', encoding='utf-8').read()

print_lines()
print(JSONParcer(data).parse())
print_lines()
print(JSONParcer("{}").parse())
print_lines()

data = open("test.json", encoding="utf-8").read()
print(JSONParcer(data).parse())