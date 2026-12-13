#!/bin/env python3

import random
import frops
from frops.fconf import FropsConfig
from frops.defaults import *
from cli import parse_args


def main():
    args = parse_args()

    if args.seed is not None:
        random.seed(args.seed)

    conf: FropsConfig = FropsConfig(
        input_len=args.inputlen,
        test_len=args.testlen,
        input_max=args.inputmax,
        test_max=args.testmax,
        epoch=args.epoch,
        learn_rate=args.learnrate,
        skip_training=args.notrain,
        load_path=args.load,
        save_path=args.save,
        verbose_mode=args.verbose,
    )

    frops.runfrops(conf)


if __name__ == "__main__":
    main()
