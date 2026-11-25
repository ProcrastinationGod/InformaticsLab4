class YAMLSerializer:
    def __init__(self, bin_object, DEBUG=False):
        self.bin_object = bin_object
        self.DEBUG = DEBUG

    def serialize(self):
        depth = 0
        return self.serialize_value(self.bin_object, depth)["string"]

    def serialize_dict(self, d, depth=0, in_list=False):
        serial_string = ""

        if len(d) == 0:
            serial_string += r'{}'
            return serial_string
             
        dict_items = tuple(d.items())

        for i in range(len(dict_items)):
            key = dict_items[i][0]
            value = dict_items[i][1]
            serialized_value = self.serialize_value(value, depth + 1)
            
            if i != 0:
                serial_string += '\n'
            if not (in_list and i == 0):
                serial_string += " "*2*(depth - 1)

            serial_string += self.serialize_string(key)
            # if self.DEBUG:
            #     print(serialized_value)
            serial_string += ":"
            if serialized_value["type"] not in {"dict", "list"}:
                serial_string += " "
            else:
                serial_string += '\n'
            serial_string += serialized_value["string"]

        return serial_string

    def serialize_list(self, list_val, depth=0, in_list=False):
        serial_string = ""

        if not list_val:
            serial_string += r'[]'
            return serial_string

        for i in range(len(list_val)):
            value = list_val[i]
            serialized_value = self.serialize_value(value, depth + 1, True)

            if i != 0:
                serial_string += '\n'

            if not (in_list and i == 0):
                serial_string += " "*2*(depth - 1)
            serial_string += "- "
            serial_string += serialized_value["string"]
        return serial_string
        
    def serialize_value(self, value, depth=0, in_list=False):
        if type(value) == dict:
            return_val = {"string" : self.serialize_dict(value, depth, in_list), "type" : "dict"} 
            if self.DEBUG:
                print(return_val)
            if return_val["string"] == "{}":
                return {"string" : return_val["string"], "type" : "empty_dict"}
            return return_val
        elif type(value) == str:
            return {"string" : self.serialize_string(value), "type" : "str"}
        elif type(value) == list:
            return_val = {"string" : self.serialize_list(value, depth, in_list), "type" : "list"} 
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
        if len(string) == 0:
            return "''"

        if "\n" in string or "\r" in string or "\t" in string:
            escaped = string.replace("\\", "\\\\").replace('"', '\\"').replace("\n", "\\n").replace("\r", "\\r").replace("\t", "\\t")
            return f'"{escaped}"'

        special_chars = set(",:{}[]#&*!|>'\"%@`")
        is_special_word = string.lower() in {"true", "false", "null", "yes", "no", "on", "off", "~"}
        starts_with_bad_char = string[0] in "-? " or string[-1] == " "

        is_number_like = False
        try:
            float(string)
            is_number_like = True
        except ValueError:
            pass

        if (any(ch in special_chars for ch in string) or is_special_word or starts_with_bad_char or is_number_like):
            escaped = string.replace("'", "''")
            return f"'{escaped}'"

        return string

    def serialize_number(self, number):
        serial_string = ""
        serial_string += str(number)
        
        return serial_string

    def serialize_special_value(self, value):
        d = {None : "null", True : "true", False : "false"}
        return d[value]