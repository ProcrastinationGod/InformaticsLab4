class XMLSerializer:
    def __init__(self, bin_object, DEBUG=False):
        self.bin_object = bin_object
        self.DEBUG = DEBUG

    def serialize(self):
        obj = self.bin_object

        if type(obj) == list:
            body = self.serialize_value(obj, 2, in_dict_key="item")["string"]
        else:
            body = self.serialize_value(obj, 1)["string"]

        if not body:
            return "<root />"
        if type(obj) in (dict, list):
            return "<root>\n" + body + "\n</root>"
        return "<root>" + body + "</root>"

    def serialize_dict(self, d, depth=0):
        serial_string = ""

        if len(d) == 0:
            return serial_string

        dict_items = tuple(d.items())
        indent = " " * 2 * depth

        for i in range(len(dict_items)):
            key = dict_items[i][0]
            value = dict_items[i][1]
            serialized_key = self.serialize_key(key)
            serialized_value = self.serialize_value(value, depth + 1, in_dict_key=serialized_key)
            value_string = serialized_value["string"]
            value_type = serialized_value["type"]

            if i != 0:
                serial_string += '\n'

            if not value_string:
                # пустое значение: None, {}, [] или ""
                serial_string += indent + "<" + serialized_key + " />"
            elif value_type == "list":
                # список сам расставляет повторяющиеся теги <key> и отступы
                serial_string += value_string
            elif value_type == "dict":
                serial_string += indent + "<" + serialized_key + ">"
                serial_string += '\n'
                serial_string += value_string
                serial_string += '\n'
                serial_string += indent + "</" + serialized_key + ">"
            else:
                serial_string += indent + "<" + serialized_key + ">"
                serial_string += value_string
                serial_string += "</" + serialized_key + ">"

        return serial_string

    def serialize_list(self, list_val, depth=0, in_dict_key=False):
        if not list_val:
            return ""

        indent = " " * 2 * (depth - 1 if in_dict_key else depth)
        parts = []

        for value in list_val:
            serialized_value = self.serialize_value(value, depth, in_dict_key)
            value_string = serialized_value["string"]
            value_type = serialized_value["type"]

            if value_type == "list" or not in_dict_key:
                if value_string:
                    parts.append(value_string)
            elif not value_string:
                parts.append(indent + "<" + in_dict_key + " />")
            elif value_type == "dict":
                parts.append(indent + "<" + in_dict_key + ">\n" + value_string + "\n" + indent + "</" + in_dict_key + ">")
            else:
                parts.append(indent + "<" + in_dict_key + ">" + value_string + "</" + in_dict_key + ">")

        return "\n".join(parts)

    def serialize_value(self, value, depth=0, in_dict_key=False):
        if type(value) == dict:
            return_val = {"string" : self.serialize_dict(value, depth), "type" : "dict"}
            if self.DEBUG:
                print(return_val)
            if return_val["string"] == "{}":
                return {"string" : return_val["string"], "type" : "empty_dict"}
            return return_val
        elif type(value) == str:
            return {"string" : self.serialize_string(value), "type" : "str"}
        elif type(value) == list:
            return_val = {"string" : self.serialize_list(value, depth, in_dict_key), "type" : "list"}
            if self.DEBUG:
                print(return_val)
            if return_val["string"] == "[]":
                return {"string" : return_val["string"], "type" : "empty_list"}
            return return_val
        elif type(value) == int or type(value) == float:
            return {"string" : self.serialize_number(value), "type" : "number"}
        elif value in {True, False, None}:
            return {"string" : self.serialize_special_value(value), "type" : "special_type"}
        else:
            if self.DEBUG:
                print(type(value))
            raise ValueError("Значение не понятно")

    def serialize_string(self, string):
        return string

    def serialize_key(self, key):
        key = str(key)
        result = "".join(ch if (ch.isalnum() or ch in "_-.") else "_" for ch in key)
        if not result or not (result[0].isalpha() or result[0] == "_"):
            result = "_" + result
        return result

    def serialize_number(self, number):
        serial_string = str(number)

        return serial_string

    def serialize_special_value(self, value):
        d = {None : "", True : "true", False : "false"}
        return d[value]