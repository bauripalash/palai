#include "model.h"
#include <stdio.h>
#include <stdlib.h>
#include <time.h>

int main(int argc, char **argv) {
    srand((unsigned int)time(NULL));
    FropsModel *model = NewRandomFropsModel();
	if (model == NULL) {
		printf("[Error] Failed to create Frops Model :(\n");
		return 1;
	}
    printf("Frops: w1=%f, w2=%f, b=%f\n", model->w1, model->w2, model->b);
    printf("Predict: %d + %d = %f\n", 1, 2, FropsModelPredict(model, 1, 2));
    FreeFropsModel(model);
    return 0;
}
