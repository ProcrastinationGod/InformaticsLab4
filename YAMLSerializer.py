class YAMLSerializer:
    def __init__(self, bin_object):
        self.bin_object = bin_object

    def serialize(self):
        depth = 0
        return self.serialize_value(self.bin_object)["string"]

    def serialize_dict(self, d, depth=0):
        serial_string = ""

        if len(d) == 0:
            serial_string += r'{}'
            return serial_string
             
        if depth != 0:
            serial_string += '\n'

        serial_string += " "*2*depth
        
        depth += 1

        dict_items = tuple(d.items())

        for i in range(len(dict_items)):
            if i != 0:
                serial_string += '\n'
            key = dict_items[i][0]
            value = dict_items[i][1]
            serial_string += self.serialize_string(key)
            serialized_value = self.serialize_value(value, depth)
            serial_string += ":"
            if serialized_value["type"] not in {"dict", "list"}:
                serial_string += " "
            serial_string += serialized_value["string"]

        return serial_string

    def serialize_list(self, list_val, depth=0):
        serial_string = ""

        if len(list_val) == 0:
            serial_string += r'[]'
            return
        
        
        depth += 1

        for i in range(len(list_val)):
            if i != 0:
                serial_string += '\n'
            serial_string += " "*2*(depth-1)
            serial_string += "- "
            value = list_val[i]
            serial_string += self.serialize_value(value, depth)["string"]
        return serial_string
        
    def serialize_value(self, value, depth=0):
        if type(value) == dict:
            return {"string" : self.serialize_dict(value, depth), "type" : "dict"}
        elif type(value) == str:
            return {"string" : self.serialize_string(value), "type" : "str"}
        elif type(value) == list:
            return {"string" : self.serialize_list(value, depth), "type" : "list"}
        elif type(value) == int or type(value) == float:
            return {"string" : self.serialize_number(value), "type" : "number"}

    def serialize_string(self, string):
        serial_string = ""
        if any(x in string for x in r",:{}"):
            serial_string += "\'" + string + "\'"
        elif len(string) != 0:
            serial_string += str(string)
        else:
            serial_string += "\'\'"

        return serial_string

    def serialize_number(self, number):
        serial_string = ""
        serial_string += str(number)
        
        return serial_string
