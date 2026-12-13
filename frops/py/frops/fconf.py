from dataclasses import dataclass
from frops.defaults import *


@dataclass(frozen=True, slots=True)
class FropsConfig:
    input_len : int = FROPS_DEF_INPUT_LEN
    test_len : int = FROPS_DEF_TEST_LEN
    input_max : int = FROPS_DEF_INPUT_MAX
    test_max : int = FROPS_DEF_TEST_MAX
    epoch : int = FROPS_DEF_EPOCH_MAX
    learn_rate : float = FROPS_DEF_LEARN_RATE
    skip_training : bool = False

    load_path : str | None = None
    save_path : str | None = None

    verbose_mode : bool = False

    @property
    def load_weights(self) -> bool:
        return self.load_path is not None

    @property
    def save_weights(self) -> bool:
        return self.save_path is not None

    def __post_init__(self):
        if self.input_len <= 0:
            raise ValueError("Input length must be positive")
        
        if self.test_len <= 0:
            raise ValueError("Test length must be positive")

        if self.epoch < 0:
            raise ValueError("Epoch cannot be negetive")

        if self.learn_rate <= 0:
            raise ValueError("Learning rate must be positive")


