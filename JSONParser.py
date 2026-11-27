
class JSONParser:
    # ЕСКЕЙП СИМВОЛЫ, ПРИМЕНЯЕТСЯ В parse_string
    ESCAPES = {'"': '"', '\\': '\\', '/': '/', 'b': '\b', 'f': '\f', 'n': '\n', 'r': '\r', 't': '\t'}

    # pos текущий указатель, text сам текст, text_length длина текста, переведен в отдельную переменную для ускорения работы команды
    def __init__(self, text):
        self.pos = 0
        self.text = text
        self.text_length = len(text)

    # Пропускает символы пробела, переноса и т.д., которые не имеют значения в json
    def skip_space(self):
        while self.pos < self.text_length and self.text[self.pos] in {' ', '\t', '\n', '\r'}:
            self.pos += 1

    # Самая функция парса
    def parse(self):
        # Пропускаем спейсы
        self.skip_space()
        # файл json содержит базу, которая является каким-то объектом
        base = self.parse_value()
        # Опять пропуск спейсов
        self.skip_space()
        # Если после пропуска спейса и парсинга базы что то ещё осталось, то вызываем ошибку
        if self.pos < self.text_length:
            raise ValueError("Ошибка в записи")
        return base

    # Парсим значение
    def parse_value(self):
        char = self.text[self.pos]

        if char == '{':
            return self.parse_object()
        elif char == '"':
            return self.parse_string()
        elif char in '0123456789-':
            return self.parse_number()
        elif char == '[':
            return self.parse_array()
        elif char == 't':
            if self.text[self.pos: self.pos + 4] != 'true':
                raise ValueError("Ошибка в записи")
            self.pos += 4
            return True
        elif char == 'f':
            if self.text[self.pos: self.pos + 5] != 'false':
                raise ValueError("Ошибка в записи")
            self.pos += 5
            return False
        elif char == 'n':
            if self.text[self.pos: self.pos + 4] != 'null':
                raise ValueError("Ошибка в записи")
            self.pos += 4
            return None
        else:
            raise ValueError("Ошибка в записи")


    def parse_string(self):
        # Нужно для parse_object ведь ключ могут являться только строками, если ключ не строка, то будет ошибка
        if self.text[self.pos] != '"':
            raise ValueError("Ожидалась строка")
        
        self.pos += 1
        string = ""

        while self.pos < self.text_length:
            char = self.text[self.pos]
            if char == '"':
                self.pos += 1
                return string
            elif char == '\\':
                # Видем символ экранирования
                self.pos += 1
                char = self.text[self.pos]
                if char == 'u':
                    hex_digits = self.text[self.pos + 1 : self.pos + 5]
                    if len(hex_digits) != 4:
                        raise ValueError("Некорректная \\u-последовательность")
                    string += chr(int(hex_digits, 16))
                    self.pos += 4
                else:
                    string += self.ESCAPES[char]
                
            else:
                string += char
            self.pos += 1

    def parse_number(self):
        # number = [ "-" ] , ( "0" | digit1-9 , { digit } ) , [ "." , digit , { digit } ] , [ ( "e" | "E" ) , [ "+" | "-" ] , digit , { digit } ] ;
        is_float = False
        start = self.pos
        digit_start = self.pos

        if self.pos < self.text_length and self.text[self.pos] == '-':
            self.pos += 1
            digit_start = self.pos

        if self.pos < self.text_length and self.text[self.pos] in '123456789':
            self.pos += 1
            while self.pos < self.text_length and self.text[self.pos] in '0123456789':
                self.pos += 1
        elif self.pos < self.text_length and self.text[self.pos] == '0':
            self.pos += 1
        else:
            raise ValueError(f"Ожидалась цифра")

        if digit_start == self.pos:
            raise ValueError(f"Ожидалась цифра")

        # Дробная часть
        if self.pos < self.text_length and self.text[self.pos] == '.':
            is_float = True
            self.pos += 1
            frac_start = self.pos
            while self.pos < self.text_length and self.text[self.pos] in '0123456789':
                self.pos += 1
            if frac_start == self.pos:
                raise ValueError(f"Ожидалась цифра после точки")

        # Экспонента
        if self.pos < self.text_length and self.text[self.pos] in 'eE':
            is_float = True
            self.pos += 1
            if self.pos < self.text_length and self.text[self.pos] in '+-':
                self.pos += 1
            exp_start = self.pos
            while self.pos < self.text_length and self.text[self.pos] in '0123456789':
                self.pos += 1
            if exp_start == self.pos:
                raise ValueError(f"Ожидалась цифра в экспоненте")

        # Некорректный хвост (например, 123abc или 1_000)
        if self.pos < self.text_length and (self.text[self.pos].isalpha() or self.text[self.pos] in '._'):
            raise ValueError(f"Некорректный суффикс числа")

        str_num = self.text[start:self.pos]
        return float(str_num) if is_float else int(str_num)

        
    def parse_array(self):
        self.pos += 1
        json_array = []
        self.skip_space()
        char = self.text[self.pos]

        if char == ']':
            self.pos += 1
            return json_array

        while self.pos < self.text_length:
            value = self.parse_value()
            json_array.append(value)
            self.skip_space()

            char = self.text[self.pos]

            if char == ']':
                self.pos += 1
                return json_array
            
            if char == ',':
                self.pos += 1
                self.skip_space()
            else:
                # Если после value не было запятой то ошибка
                raise ValueError("Ожидалось \",\" или \"]\"")
    
    def parse_object(self):
        self.pos += 1
        json_object = {}

        self.skip_space()
        char = self.text[self.pos]

        if char == '}':
            self.pos += 1
            return json_object

        while self.pos < self.text_length:
            # Ключи в JSON только строки
            key = self.parse_string()

            self.skip_space()

            char = self.text[self.pos]

            if char != ':':
                raise ValueError("Ожидалось : после ключа")
            
            self.pos += 1

            self.skip_space()

            value = self.parse_value()
            json_object[key] = value

            self.skip_space()
            char = self.text[self.pos]

            if char == '}':
                self.pos += 1
                return json_object
            
            if char == ',':
                self.pos += 1
                self.skip_space()
            else:
                raise ValueError("Ожидалось \",\" или \"}\"")