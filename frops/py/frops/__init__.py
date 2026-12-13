from frops.fconf import FropsConfig
from frops.model import FropsModel


def runfrops(config : FropsConfig):
    frops : FropsModel = FropsModel(config)
    print("==== Start Setting Up ====")

    if config.load_weights and config.load_path is not None:
        frops.load_weights(config.load_path)
    else:
        frops.gen_weights()

    frops.gen_inputs()
    frops.gen_tests()

    print("===== End Setting Up =====")
    print("===== Start Training =====")
    frops.train()
    print("====== End Training ======")
    print("==== Start Prediction ====")
    frops.prediction()
    print("===== End Prediction =====")

    if config.save_weights and config.save_path is not None:
        frops.save_weights(config.save_path)
