from training import FropsAOTraining

def main():
    trainer = FropsAOTraining()
    trainer.verbose = True
    trainer.generate_data()
    trainer.train()
    print(trainer.model)
    _ = trainer.test()
    trainer.model.save()


if __name__ == "__main__":
    main()
