from typing import override
from enum import IntEnum, unique

@unique
class FropsOp(IntEnum):
    ADD = 1
    SUB = 2
    MUL = 3
    DIV = 4

    @override
    def __str__(self) -> str:
        match self:
            case FropsOp.ADD:
                return "+"
            case FropsOp.SUB:
                return "-"
            case FropsOp.MUL:
                return "x"
            case FropsOp.DIV:
                return "/"

    def addsub_sym(self) -> int:
        if self == FropsOp.ADD:
            return 1
        elif self == FropsOp.SUB:
            return -1
        return 1
