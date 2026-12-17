import random

from fropsao import FropsAO

FAO_DEF_INPUT_LEN = 10000
FAO_DEF_TEST_LEN = 10000
FAO_DEF_INPUT_MAX = 100
FAO_DEF_TEST_MAX = 100
FAO_DEF_EPOCH = 1000
FAO_DEF_LEARN_RATE = 0.00001


class FropsAOTraining:
    def __init__(
        self,
        inputlen: int = FAO_DEF_INPUT_LEN,
        testlen: int = FAO_DEF_TEST_LEN,
        inputmax: int = FAO_DEF_INPUT_MAX,
        testmax: int = FAO_DEF_TEST_MAX,
        epoch: int = FAO_DEF_EPOCH,
        learrate: float = FAO_DEF_LEARN_RATE,
        verbose: bool = False,
    ) -> None:
        self.inputlen: int = inputlen
        self.testlen: int = testlen
        self.inputmax: int = inputmax
        self.testmax: int = testmax
        self.epoch: int = epoch
        self.learnrate: float = learrate


        self.inputs: list[tuple[int, int, int]] = []
        self.tests: list[tuple[int, int, int]] = []
        self.verbose: bool = verbose

        self.model: FropsAO = FropsAO(
            random.random(), random.random(), random.random()
        )

    def generate_data(self):
        for _ in range(self.inputlen):
            ia: int = random.randint(0, self.inputmax)
            ib: int = random.randint(0, self.inputmax)
            ic: int = ia + ib
            self.inputs.append((ia, ib, ic))

        for _ in range(self.testlen):
            ta: int = random.randint(0, self.testmax)
            tb: int = random.randint(0, self.testmax)
            tc: int = ta + tb
            self.tests.append((ta, tb, tc))

    def train_single(self, a: int, b: int, c: int) -> float:
        predicted = self.model.predict(a, b)
        correct = c
        loss = (predicted - correct) ** 2

        gradient_w1 = 2 * (predicted - correct) * a
        gradient_w2 = 2 * (predicted - correct) * b
        gradient_b = 2 * (predicted - correct)

        self.model.w1 -= self.learnrate * gradient_w1
        self.model.w2 -= self.learnrate * gradient_w2
        self.model.b -= self.learnrate * gradient_b

        return loss

    def train_epoch(self) -> float:
        loss: float = 0.0

        for a, b, c in self.inputs:
            loss += self.train_single(a, b, c)

        return loss / len(self.inputs)

    def train(self):
        for i in range(self.epoch):
            avgloss = self.train_epoch()
            if self.verbose:
                print(f"\rEpoch: {i} | Average Loss : {avgloss:.15e}", end="")

        if self.verbose:
            print()

    def test(self) -> float:
        loss : float = 0.0
        for a, b, c in self.tests:
            predicted = self.model.predict(a, b)
            curloss = (predicted - c) ** 2
            if self.verbose:
                print(f"{a} + {b} = {predicted} | Correct: {c} | Loss: {curloss}")
            loss += curloss


        return loss / len(self.tests)
