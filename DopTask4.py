import time
import json
import yaml
from JSONParser import JSONParser
from YAMLSerializer import YAMLSerializer

with open("schedule.json", encoding="utf-8") as f:
    json_data = f.read()

N = 100

def bench(func):
    best = float("inf")
    t0 = time.perf_counter()
    for i in range(N):
        func()
    best = min(best, time.perf_counter() - t0)
    return best

ref = json.loads(json_data)
parsed = JSONParser(json_data).parse()

results = {
    "парсинг: мой": bench(lambda: JSONParser(json_data).parse()),
    "парсинг: json": bench(lambda: json.loads(json_data)),
    "yaml: мой": bench(lambda: YAMLSerializer(parsed).serialize()),
    "yaml: safe_dump": bench(lambda: yaml.safe_dump(ref, allow_unicode=True, sort_keys=False)),
    "всё: мой": bench(lambda: YAMLSerializer(JSONParser(json_data).parse()).serialize()),
    "всё: библиотеки": bench(lambda: yaml.safe_dump(json.loads(json_data), allow_unicode=True, sort_keys=False)),
}

for name, t in results.items():
    print(f"{name:22s} {t:.3f} с на {N} запусков")