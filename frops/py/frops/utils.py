import random
import math

from frops.op import FropsOp

def doop(a: int, b: int, op: FropsOp) -> int:
    match op:
        case FropsOp.ADD:
            return a + b
        case FropsOp.SUB:
            return a - b
        case FropsOp.MUL:
            return a * b
        case FropsOp.DIV:
            return math.floor(a / b)  # temporary solution


def gen_random_input_add_entry(
    mx: int = 99, op: FropsOp = FropsOp.ADD
) -> tuple[int, int, int, FropsOp]:
    x = random.randint(1, mx)
    y = random.randint(1, mx)
    z = doop(x, y, op)
    return (x, y, z, op)


def gen_random_test_entry(
    mx: int = 99, op: FropsOp = FropsOp.ADD
) -> tuple[int, int, int, FropsOp]:
    x = random.randint(1, mx)
    y = random.randint(1, mx)
    z = doop(x, y, op)
    return (x, y, z, op)


def error_percentage(predicted: float, correct: float) -> float | None:
    if correct == 0:
        return None

    return abs(predicted - correct) / abs(correct) * 100
