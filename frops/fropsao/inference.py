import argparse
from fropsao import FropsAO

FAO_DEFAULT_WEIGHTS = "fropsao_weights.json"

class FropsAOInference:
    def __init__(self, weights : str = FAO_DEFAULT_WEIGHTS) -> None:
        self.model : FropsAO = FropsAO(0.0, 0.0, 0.0)
        self.model.load(weights)

    def predict(self, a : float, b : float) -> float:
        return self.model.predict(a, b)

class CliArgs(argparse.Namespace):
    a : float
    b : float
    weights : str = FAO_DEFAULT_WEIGHTS

def main():
    parser = argparse.ArgumentParser(description="Frops AO")
    _ = parser.add_argument("a", type=float, help="First Number")
    _ = parser.add_argument("b", type=float, help="Second Number")
    _ = parser.add_argument("-w", "--weights", default=FAO_DEFAULT_WEIGHTS)
    args = parser.parse_args(namespace=CliArgs())

    fi = FropsAOInference(args.weights)
    result = fi.predict(args.a, args.b)

    print(f"{args.a} + {args.b} = {result}")

if __name__ == "__main__":
    main()

