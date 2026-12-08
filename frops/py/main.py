#!/bin/env python3

import json
import math
import os
import random
import argparse
from enum import IntEnum, unique
from typing import override

DEFAULT_LEARN_RATE = 0.0001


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


def error_percentage(predicted: float, correct: float) -> float | None:
    if correct == 0:
        return None

    return abs(predicted - correct) / abs(correct) * 100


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


class Frops:
    def __init__(
        self,
        inputlen: int = 1000,
        testlen: int = 1000,
        epoch: int = 1000,
        learnrate: float = DEFAULT_LEARN_RATE,
        inputmax: int = 99,
        testmax: int = 99,
    ) -> None:
        self.inputlen: int = inputlen
        self.testlen: int = testlen
        self.epoch: int = epoch
        self.learnrate: float = learnrate

        self.inputmax: int = inputmax
        self.testmax: int = testmax

        self.inputs: list[tuple[int, int, int, FropsOp]] = []
        self.tests: list[tuple[int, int, int, FropsOp]] = []

        self.eq: FropsEq = FropsEq()
        self.skip_train: bool = False
        self.verbose: bool = False

    def gen_weights(self):
        self.eq.initw()

    def load_weights(self, filename: str):
        if not os.path.exists(filename):
            raise FileNotFoundError(f"Failed to find {filename}")

        with open(filename, "r") as f:
            raw_weights = json.load(f)
            self.eq.w1 = raw_weights["w1"]
            self.eq.w2 = raw_weights["w2"]
            self.eq.b = raw_weights["b"]

    def save_weights(self, filename: str):
        with open(filename, "w") as f:
            _ = f.write(self.eq.json())

    def gen_inputs(self, op: FropsOp = FropsOp.ADD):
        self.inputs.clear()
        for _ in range(self.inputlen):
            self.inputs.append(
                gen_random_input_add_entry(
                    self.inputmax,
                    FropsOp(random.randint(FropsOp.ADD, FropsOp.SUB)),
                )
            )

    def gen_tests(self, op: FropsOp = FropsOp.ADD):
        self.tests.clear()
        for _ in range(self.testlen):
            self.tests.append(
                gen_random_test_entry(
                    self.testmax,
                    FropsOp(random.randint(FropsOp.ADD, FropsOp.SUB)),
                )
            )

    def train_single(self, a: int, b: int, c: int, op: FropsOp) -> float:

        predicted = self.eq.p(a, b, op)
        loss = (predicted - c) ** 2

        gw1 = 2 * (predicted - c) * a
        gw2 = 2 * (predicted - c) * b * op.addsub_sym()
        gb = 2 * (predicted - c)

        self.eq.w1 -= self.learnrate * gw1
        self.eq.w2 -= self.learnrate * gw2
        self.eq.b -= self.learnrate * gb

        return loss

    def train_epoch(self) -> float:
        loss: float = 0.0

        for a, b, c, op in self.inputs:
            loss += self.train_single(a, b, c, op)

        return loss / self.inputlen

    def train(self):
        if self.skip_train:
            return

        for i in range(self.epoch):
            avgloss = self.train_epoch()
            print(f"\r\tE{i}: Average Loss: {avgloss:.15f}", end="")

        print("")

    def prediction(self):
        errors: list[float] = []

        for a, b, c, op in self.tests:
            predicted = self.eq.p(a, b, op)
            correct = c

            abs_error = abs(predicted - correct)
            percentage = error_percentage(predicted, correct)
            if percentage is None:
                percentage = 0
            errors.append(abs_error)

            if self.verbose:
                print(
                    f"\t{a} {op} {b} = {round(predicted)} | "
                    + f"Correct : {correct} | "
                    + f"Abs Err : {abs_error:.15f} | "
                    + f"Error : {percentage:.4e}%"
                )

        max_err = max(errors)
        mae = sum(errors) / len(errors)

        print("\t==== Evaluation ====")
        print(f"\tTest samples : {self.testlen}")
        print(f"\tMax error : {max_err}")
        print(f"\tMAE : {mae}")
        print("\t====================")
        print(f"\t{self.eq}")
        print("\t====================")


def main():
    parser = argparse.ArgumentParser()
    _ = parser.add_argument(
        "-i",
        "--inputlen",
        type=int,
        default=1000,
        help="Count of Input Data to generate",
    )
    _ = parser.add_argument(
        "-t",
        "--testlen",
        type=int,
        default=1000,
        help="Count of Tests Data to generate",
    )
    _ = parser.add_argument(
        "-e", "--epoch", type=int, default=1000, help="Epoch of Training"
    )

    _ = parser.add_argument(
        "-x",
        "--inputmax",
        type=int,
        default=99,
        help="Max value in operands for Input Data",
    )

    _ = parser.add_argument(
        "-y",
        "--testmax",
        type=int,
        default=99,
        help="Max value in operands for Tests Data",
    )

    _ = parser.add_argument(
        "-l",
        "--load",
        help="Load Weights data from json file",
    )
    _ = parser.add_argument(
        "-s",
        "--save",
        help="Save Weights data to json file",
    )

    _ = parser.add_argument(
        "-v", "--verbose", action="store_true", help="Enable verbose output"
    )

    _ = parser.add_argument(
        "--seed",
        type=int,
        help="Random seed for reproducibility",
    )

    args = parser.parse_args()

    if args.seed is not None:
        random.seed(args.seed)

    if args.inputlen <= 0 or args.testlen <= 0:
        parser.error("Input and test lengths must be positive")

    if args.inputmax <= 0 or args.testmax <= 0:
        parser.error("Operand maximums must be positive")

    if args.epoch < 0:
        parser.error("Epoch cannot be negative")

    frops = Frops(
        inputlen=args.inputlen,
        testlen=args.testlen,
        epoch=args.epoch,
        inputmax=args.inputmax,
        testmax=args.testmax,
    )
    frops.verbose = args.verbose

    print("==== Start Setting Up ====")
    if args.load is None:
        frops.gen_weights()
    else:
        frops.load_weights(args.load)
        frops.skip_train = True

    frops.gen_inputs(FropsOp.SUB)
    frops.gen_tests(FropsOp.SUB)
    print("===== End Setting Up =====")
    print("===== Start Training =====")
    frops.train()
    print("====== End Training ======")
    print("==== Start Prediction ====")
    frops.prediction()
    print("===== End Prediction =====")

    if args.save is not None:
        frops.save_weights(args.save)


if __name__ == "__main__":
    main()
