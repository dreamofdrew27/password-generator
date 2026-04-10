import random
from config import PasswordConfig


class PasswordGenerator:
    def __init__(self, config: PasswordConfig):
        self.config = config
        self.charset = config.build_charset()

    def generate(self) -> str:
        password = ""

        for _ in range(self.config.length):
            password += random.choice(self.charset)

        return password
