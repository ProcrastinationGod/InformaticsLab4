from JSONParser import JSONParser


def print_lines():
    print("-"*20)


data_1 = open('schedule.json', encoding='utf-8').read()

data_1_parsed = JSONParser(data_1).parse()

print(data_1_parsed)