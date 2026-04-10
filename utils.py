def get_bool_input(prompt: str) -> bool:
    value = input(prompt).lower()
    return value == "y"
