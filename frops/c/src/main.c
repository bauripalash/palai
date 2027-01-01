#include "trainer.h"
#include <stdio.h>

int main(int argc, char **argv) {
    FropsConfig *conf = NewFropsConfig();
	conf->inputLen = 1000;
	conf->epochs = 10000;
    if (conf == NULL) {
        printf("[Error] Failed to create Frops Config :(\n");
        return 1;
    }
    conf->verboseMode = true;
    FropsTrainer *trainer = NewFropsTrainer(conf);
    if (trainer == NULL) {
        FreeFropsConfig(conf);
        printf("[Error] Failed to create Frops Trainer :(\n");
        return 1;
    }

    FropsSetupData(trainer);
    FropsTrainerTrain(trainer);
    FropsTrainerTest(trainer);
    printf(
        "[Weights] w1=%f, w2=%f, b=%f\n", trainer->model->w1,
        trainer->model->w2, trainer->model->b
    );
    printf("%d + %d = %f\n", 1, 2, FropsModelPredict(trainer->model, 1, 2));

    FreeFropsTrainer(trainer);
    FreeFropsConfig(conf);

    return 0;
}
