import argparse
from frops.defaults import *


class CliArgs(argparse.Namespace):
    inputlen: int = FROPS_DEF_INPUT_LEN
    testlen: int = FROPS_DEF_TEST_LEN
    epoch: int = FROPS_DEF_EPOCH_MAX
    inputmax: int = FROPS_DEF_INPUT_MAX
    testmax: int = FROPS_DEF_TEST_MAX
    learnrate: float = FROPS_DEF_LEARN_RATE

    load: str | None = None
    save: str | None = None
    seed: int | None = None

    notrain: bool = False
    verbose: bool = False


def parse_args() -> CliArgs:
    parser = argparse.ArgumentParser(
        formatter_class=argparse.ArgumentDefaultsHelpFormatter
    )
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
        "-r",
        "--learnrate",
        type=float,
        default=FROPS_DEF_LEARN_RATE,
        help="Learn rate for Frops model",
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
        "--notrain", action="store_true", help="Skip Training"
    )
    _ = parser.add_argument(
        "-v", "--verbose", action="store_true", help="Enable verbose output"
    )

    _ = parser.add_argument(
        "--seed",
        type=int,
        help="Random seed for reproducibility",
    )

    args = parser.parse_args(namespace=CliArgs())

    if args.inputlen <= 0 or args.testlen <= 0:
        parser.error("Input and test lengths must be positive")

    if args.inputmax <= 0 or args.testmax <= 0:
        parser.error("Operand maximums must be positive")

    if args.epoch < 0:
        parser.error("Epoch cannot be negative")

    if args.learnrate <= 0:
        parser.error("Learning rate must be positive")

    return args
