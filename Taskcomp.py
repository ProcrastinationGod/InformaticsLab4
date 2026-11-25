import json
from JSONParser import JSONParser
import time

json_data = open("schedule.json", encoding='utf-8').read()

start_time = time.perf_counter()
for i in range(100):
    parse_1 = JSONParser(json_data).parse()
end_time = time.perf_counter()

elapsed_time = end_time - start_time
print(f"Время парсинга: {elapsed_time:.6f} сек.")

start_time = time.perf_counter()
for i in range(100):
    parse_2 = json.loads(json_data)
end_time = time.perf_counter()

elapsed_time = end_time - start_time
print(f"Время парсинга: {elapsed_time:.6f} сек.")