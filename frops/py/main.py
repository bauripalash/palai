#!/bin/env python3

import json
import os
import random
import argparse

DEFAULT_LEARN_RATE = 0.0001


def error_percentage(predicted: float, correct: float) -> float | None:
    if correct == 0:
        return None

    return abs(predicted - correct) / abs(correct) * 100


def gen_random_input_add_entry(mx: int = 99) -> tuple[int, int, int]:
    x = random.randint(1, mx)
    y = random.randint(1, mx)
    z = x + y
    return (x, y, z)


def gen_random_test_entry(mx: int = 99) -> tuple[int, int]:
    x = random.randint(1, mx)
    y = random.randint(1, mx)
    return (x, y)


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

        self.inputs: list[tuple[int, int, int]] = []
        self.tests: list[tuple[int, int]] = []

        self.weights: dict[str, float] = {
            "w1": 0.0,
            "w2": 0.0,
            "b": 0.0,
        }
        self.skip_train: bool = False

    def gen_weights(self):
        self.weights["w1"] = random.random()
        self.weights["w2"] = random.random()
        self.weights["b"] = random.random()

    def load_weights(self, filename: str):
        if not os.path.exists(filename):
            raise FileNotFoundError(f"Failed to find {filename}")

        with open(filename, "r") as f:
            self.weights = json.load(f)

    def save_weights(self, filename: str):
        with open(filename, "w") as f:
            json.dump(self.weights, f, indent=4)

    def gen_inputs(self):
        self.inputs.clear()
        for _ in range(self.inputlen):
            self.inputs.append(gen_random_input_add_entry(self.inputmax))

    def gen_tests(self):
        self.tests.clear()
        for _ in range(self.testlen):
            self.tests.append(gen_random_test_entry(self.testmax))

    def predict(self, x: int, y: int) -> float:
        z = self.weights["w1"] * x + self.weights["w2"] * y + self.weights["b"]
        return z

    def train_single(self, a: int, b: int, c: int) -> float:

        predicted = self.predict(a, b)
        loss = (predicted - c) ** 2

        gw1 = 2 * (predicted - c) * a
        gw2 = 2 * (predicted - c) * b
        gb = 2 * (predicted - c)

        self.weights["w1"] -= self.learnrate * gw1
        self.weights["w2"] -= self.learnrate * gw2
        self.weights["b"] -= self.learnrate * gb

        return loss

    def train_epoch(self) -> float:
        loss: float = 0.0

        for a, b, c in self.inputs:
            loss += self.train_single(a, b, c)

        return loss / self.inputlen

    def train(self):
        if self.skip_train:
            return

        for i in range(self.epoch):
            avgloss = self.train_epoch()
            print(f"\tE{i}: Average Loss: {avgloss}")

        print(
            f"Weights : w1({self.weights['w1']}), w2({self.weights['w2']}), b({self.weights['b']})"
        )

    def prediction(self):
        errors: list[float] = []

        for a, b in self.tests:
            predicted = self.predict(a, b)
            correct = a + b

            abs_error = abs(predicted - correct)
            percentage = error_percentage(predicted, correct)
            errors.append(abs_error)

            print(
                f"\t{a} + {b} = {round(predicted)} | "
                + f"Correct : {correct} | "
                + f"Abs Err : {abs_error:.15f} | "
                + f"Error : {percentage:.4e}%"
            )

        max_err = max(errors)
        mae = sum(errors) / len(errors)

        print()
        print("\t==== Evaluation ====")
        print(f"\tTest samples : {self.testlen}")
        print(f"\tMax error : {max_err}")
        print(f"\tMAE : {mae}")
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

    print("==== Start Setting Up ====")
    if args.load is None:
        frops.gen_weights()
    else:
        frops.load_weights(args.load)
        frops.skip_train = True

    frops.gen_inputs()
    frops.gen_tests()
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
