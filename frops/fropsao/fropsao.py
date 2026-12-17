import json
from typing import override


class FropsAO:
    def __init__(self, w1: float, w2: float, b: float) -> None:
        self.w1: float = w1
        self.w2: float = w2
        self.b: float = b

    @override
    def __str__(self) -> str:
        return f"FropsAO({self.w1}, {self.w2}, {self.b})"

    def predict(self, x: float, y: float) -> float:
        return self.w1 * x + self.w2 * y + self.b

    def save(self, filename: str = "fropsao_weights.json"):
        with open(filename, "w") as f:
            json.dump({"w1": self.w1, "w2": self.w2, "b": self.b}, f, indent=4)

    def load(self, filename: str = "fropsao_weights.json"):
        with open(filename, "r") as f:
            weights = json.load(f)
            try:
                self.w1 = weights["w1"]
                self.w2 = weights["w2"]
                self.b = weights["b"]
            except (
                OSError,
                json.JSONDecodeError,
                KeyError,
                TypeError,
                ValueError,
            ) as e:
                raise ValueError("Invalid weights json file provided") from e
