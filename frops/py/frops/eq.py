from typing import override
import json
import random

from frops.op import FropsOp

class FropsEq:
    def __init__(
        self, w1: float = 0.0, w2: float = 0.0, b: float = 0.0
    ) -> None:
        self.w1: float = w1
        self.w2: float = w2
        self.b: float = b

    @override
    def __str__(self) -> str:
        return f"Weights[w1:{self.w1}, w2:{self.w2}, b:{self.b}]"

    def json(self) -> str:
        return json.dumps({"w1": self.w1, "w2": self.w2, "b": self.b}, indent=4)

    def initw(self) -> None:
        self.w1 = random.random()
        self.w2 = random.random()
        self.b = random.random()

    def p(self, x: int, y: int, op: FropsOp) -> float:
        result: float = self.w1 * x + self.w2 * (y * op.addsub_sym()) + self.b
        return result
