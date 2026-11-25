class XMLSerializer:
    # Явно заданный алфавит терминалов (Sigma)
    DIGITS = {'0', '1', '2', '3', '4', '5', '6', '7', '8', '9'}
    LETTERS = set(
        "abcdefghijklmnopqrstuvwxyz"
        "ABCDEFGHIJKLMNOPQRSTUVWXYZ"
        "абвгдеёжзийклмнопрстуфхцчшщъыьэюя"
        "АБВГДЕЁЖЗИЙКЛМНОПРСТУФХЦЧШЩЪЫЬЭЮЯ"
    )
    NAME_START_CHARS = LETTERS | {'_'}
    NAME_CHARS = NAME_START_CHARS | DIGITS | {'-', '.'}
    XML_ESCAPES = {
        "&": "&amp;",
        "<": "&lt;",
        ">": "&gt;",
        '"': "&quot;",
        "'": "&apos;",
    }

    def __init__(self, bin_object, DEBUG=False):
        self.bin_object = bin_object
        self.DEBUG = DEBUG

    # Начальный символ S: <xml_doc>
    def serialize(self):
        obj = self.bin_object

        if isinstance(obj, list):
            body = self.serialize_value(obj, depth=2, in_dict_key="item")["string"]
        else:
            body = self.serialize_value(obj, depth=1)["string"]

        if not body:
            return "<root />"
        if isinstance(obj, (dict, list)):
            return f"<root>\n{body}\n</root>"
        return f"<root>{body}</root>"

    # Нетерминал <dict>: <element_list> из пар ключ-значение
    def serialize_dict(self, d, depth=0):
        if len(d) == 0:
            return ""

        indent = " " * 2 * depth
        lines = []

        for key, value in d.items():
            if not isinstance(key, str):
                raise ValueError(f"По правилам грамматики ключ должен быть строкой, получен: {type(key)}")

            serialized_key = self.serialize_key(key)
            serialized_value = self.serialize_value(value, depth + 1, in_dict_key=serialized_key)
            value_string = serialized_value["string"]
            value_type = serialized_value["type"]

            if not value_string:
                # Пустое значение (None, {}, [], "") -> самозакрывающийся тег
                lines.append(f"{indent}<{serialized_key} />")
            elif value_type == "list":
                # Непустой список сам формирует повторяющиеся теги <serialized_key>
                lines.append(value_string)
            elif value_type == "dict":
                lines.append(f"{indent}<{serialized_key}>\n{value_string}\n{indent}</{serialized_key}>")
            else:
                lines.append(f"{indent}<{serialized_key}>{value_string}</{serialized_key}>")

        return "\n".join(lines)

    # Нетерминал <list>: повторяющиеся теги <in_dict_key>
    def serialize_list(self, list_val, depth=0, in_dict_key="item"):
        if not list_val:
            return ""

        indent = " " * 2 * (depth - 1)
        lines = []

        for value in list_val:
            if isinstance(value, list):
                # Вложенный список оборачиваем в тег <in_dict_key>, внутренние элементы получают тег <item>
                inner = self.serialize_value(value, depth + 1, in_dict_key="item")["string"]
                if not inner:
                    lines.append(f"{indent}<{in_dict_key} />")
                else:
                    lines.append(f"{indent}<{in_dict_key}>\n{inner}\n{indent}</{in_dict_key}>")
            else:
                serialized_value = self.serialize_value(value, depth, in_dict_key=in_dict_key)
                value_string = serialized_value["string"]
                value_type = serialized_value["type"]

                if not value_string:
                    lines.append(f"{indent}<{in_dict_key} />")
                elif value_type == "dict":
                    lines.append(f"{indent}<{in_dict_key}>\n{value_string}\n{indent}</{in_dict_key}>")
                else:
                    lines.append(f"{indent}<{in_dict_key}>{value_string}</{in_dict_key}>")

        return "\n".join(lines)

    # Нетерминал <value>: диспетчер выбора продукции
    def serialize_value(self, value, depth=0, in_dict_key="item"):
        if isinstance(value, dict):
            res = self.serialize_dict(value, depth)
            if self.DEBUG:
                print({"string": res, "type": "dict"})
            return {"string": res, "type": "empty_dict" if res == "" else "dict"}

        elif isinstance(value, str):
            return {"string": self.serialize_string(value), "type": "str"}

        elif isinstance(value, list):
            res = self.serialize_list(value, depth, in_dict_key)
            if self.DEBUG:
                print({"string": res, "type": "list"})
            return {"string": res, "type": "empty_list" if res == "" else "list"}

        # Проверка bool и None до int, так как bool в Python наследуется от int
        elif value is None or isinstance(value, bool):
            return {"string": self.serialize_special_value(value), "type": "special_type"}

        elif isinstance(value, (int, float)):
            return {"string": self.serialize_number(value), "type": "number"}

        else:
            if self.DEBUG:
                print(type(value))
            raise ValueError(f"Неподдерживаемый тип значения: {type(value)}")

    # Терминальные правила
    def serialize_string(self, string):
        return "".join(self.XML_ESCAPES.get(ch, ch) for ch in string)

    def serialize_key(self, key):
        result = "".join(ch if ch in self.NAME_CHARS else "_" for ch in key)
        if not result or result[0] not in self.NAME_START_CHARS:
            result = "_" + result
        return result

    def serialize_number(self, number):
        return str(number)

    def serialize_special_value(self, value):
        if value is None:
            return ""
        return "true" if value else "false"
