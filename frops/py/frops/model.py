import os
import json

from frops.defaults import *
from frops.fconf import FropsConfig
from frops.op import FropsOp
from frops.eq import FropsEq

from frops.utils import *


class FropsModel:
    def __init__(
        self,
        config : FropsConfig
    ) -> None:
        self.inputlen: int = config.input_len
        self.testlen: int = config.test_len
        self.epoch: int = config.epoch
        self.learnrate: float = config.learn_rate

        self.inputmax: int = config.input_max
        self.testmax: int = config.test_max

        self.skip_train: bool = config.skip_training
        self.verbose: bool = config.verbose_mode

        self.inputs: list[tuple[int, int, int, FropsOp]] = []
        self.tests: list[tuple[int, int, int, FropsOp]] = []

        self.eq: FropsEq = FropsEq()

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

    def gen_inputs(self):
        self.inputs.clear()
        for _ in range(self.inputlen):
            self.inputs.append(
                gen_random_input_add_entry(
                    self.inputmax,
                    FropsOp(random.randint(FropsOp.ADD, FropsOp.SUB)),
                )
            )

    def gen_tests(self):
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
            print(f"\r\tE{i}: Average Loss: {avgloss:.15f} | {avgloss:.20e}", end="")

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
