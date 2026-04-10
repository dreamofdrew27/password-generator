import string


class PasswordConfig:
    def __init__(self,
                 length: int,
                 use_lower: bool,
                 use_upper: bool,
                 use_digits: bool,
                 use_symbols: bool):

        self.length = length
        self.use_lower = use_lower
        self.use_upper = use_upper
        self.use_digits = use_digits
        self.use_symbols = use_symbols

    def build_charset(self) -> str:
        charset = ""

        if self.use_lower:
            charset += string.ascii_lowercase
        if self.use_upper:
            charset += string.ascii_uppercase
        if self.use_digits:
            charset += string.digits
        if self.use_symbols:
            charset += string.punctuation

        if not charset:
            raise ValueError("No character types selected")

        return charset
