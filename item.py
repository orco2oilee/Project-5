class Item:
    def __init__(self, type: str, name: str, weight: float, value: int):
        self.type = type
        self.name = name
        self.weight = weight
        self.value = value
        self.quantity = 0
    def __str__(self) -> str:
        message = f"{self.name} x{self.quantity} - {self.type}:"
        message += f"\n  Weight: {self.weight}\tValue: {self.value}"
        return message