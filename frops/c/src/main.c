#include "trainer.h"
#include <stdio.h>
#include <stdlib.h>
#include <time.h>

int main(int argc, char **argv) {
    srand((unsigned int)time(NULL));
    FropsConfig *conf = NewFropsConfig();
    conf->verboseMode = true;
    FropsTrainer *trainer = NewFropsTrainer(conf);

    FropsSetupData(trainer);
    FropsTrainerTrain(trainer);
    FropsTrainerTest(trainer);
    printf(
        "[Weights] w1=%f, w2=%f, b=%f\n", trainer->model->w1,
        trainer->model->w2, trainer->model->b
    );
    printf("%d + %d = %f\n", 1, 2, FropsModelPredict(trainer->model, 1, 2));
    return 0;
}
