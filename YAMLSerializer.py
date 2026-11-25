class YAMLSerializer:
    # Множества терминальных символов
    SPECIAL_CHARS = set(",:{}[]#&*!|>'\"%@`")
    SPECIAL_WORDS = {"true", "false", "null"}

    def __init__(self, bin_object, DEBUG=False):
        self.bin_object = bin_object
        self.DEBUG = DEBUG

    def serialize(self):
        return self.serialize_value(self.bin_object, depth=0)["string"]

    def serialize_dict(self, d, depth=0, in_list=False):
        if len(d) == 0:
            return "{}"

        lines = []
        # Если словарь на верхнем уровне (depth == 0), отступ 0.
        # Если он внутри другого словаря depth уже увеличен на 1, поэтому (depth - 1).
        # Если он внутри элемента списка (in_list=True), последующие ключи сдвигаются на depth.
        base_indent = " " * 2 * (depth if in_list else max(0, depth - 1))

        for i, (key, value) in enumerate(d.items()):
            # Для вложенных значений внутри элемента списка увеличиваем базу отступа
            next_depth = (depth + 1) if in_list else (depth + 1)
            serialized_value = self.serialize_value(value, next_depth, in_list=False)

            line = ""
            if not (in_list and i == 0):
                line += base_indent

            line += self._serialize_key(key) + ":"

            if serialized_value["type"] not in {"dict", "list"}:
                line += " " + serialized_value["string"]
            else:
                line += "\n" + serialized_value["string"]

            lines.append(line)

        return "\n".join(lines)

    def serialize_list(self, list_val, depth=0, in_list=False):
        if not list_val:
            return "[]"

        lines = []
        base_indent = " " * 2 * (depth if in_list else max(0, depth - 1))

        for i, value in enumerate(list_val):
            next_depth = depth + 1 if in_list else max(1, depth)
            serialized_value = self.serialize_value(value, next_depth, in_list=True)

            line = ""
            if not (in_list and i == 0):
                line += base_indent

            # Если элемент списка сам является непустым списком, переносим его на новую строку
            if serialized_value["type"] == "list":
                line += "-\n" + serialized_value["string"]
            else:
                line += "- " + serialized_value["string"]

            lines.append(line)

        return "\n".join(lines)

    def serialize_value(self, value, depth=0, in_list=False):
        if isinstance(value, dict):
            res = self.serialize_dict(value, depth, in_list)
            if self.DEBUG:
                print({"string": res, "type": "dict"})
            return {"string": res, "type": "empty_dict" if res == "{}" else "dict"}
        elif isinstance(value, str):
            return {"string": self.serialize_string(value), "type": "str"}
        elif isinstance(value, list):
            res = self.serialize_list(value, depth, in_list)
            if self.DEBUG:
                print({"string": res, "type": "list"})
            return {"string": res, "type": "empty_list" if res == "[]" else "list"}
        elif value is None or isinstance(value, bool):
            return {"string": self.serialize_special_value(value), "type": "special_type"}
        elif isinstance(value, (int, float)):
            return {"string": self.serialize_number(value), "type": "number"}
        else:
            if self.DEBUG:
                print(type(value))
            raise ValueError(f"Неподдерживаемый тип значения: {type(value)}")

    def _serialize_key(self, key):
        if isinstance(key, str):
            return self.serialize_string(key)
        elif key is None or isinstance(key, bool):
            return self.serialize_special_value(key)
        elif isinstance(key, (int, float)):
            return self.serialize_number(key)
        raise ValueError(f"Неподдерживаемый тип ключа: {type(key)}")

    def serialize_string(self, string):
        if len(string) == 0:
            return "''"

        if any(ch in string for ch in ("\n", "\r", "\t")):
            escaped = (
                string.replace("\\", "\\\\").replace('"', '\\"').replace("\n", "\\n").replace("\r", "\\r").replace("\t", "\\t")
            )
            return f'"{escaped}"'

        is_special_word = string.lower() in self.SPECIAL_WORDS

        is_number_like = False
        try:
            float(string)
            is_number_like = True
        except ValueError:
            pass

        if any(ch in self.SPECIAL_CHARS for ch in string) or is_special_word or is_number_like:
            escaped = string.replace("'", "''")
            return f"'{escaped}'"

        return string

    def serialize_number(self, number):
        return str(number)

    def serialize_special_value(self, value):
        if value is None:
            return "null"
        return "true" if value else "false"
