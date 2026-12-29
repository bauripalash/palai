#ifndef FROPS_MODEL_H
#define FROPS_MODEL_H

#include "ftypes.h"

typedef struct FropsModel {
    ffloat w1;
    ffloat w2;
    ffloat b;
} FropsModel;

FropsModel *NewFropsModel(ffloat w1, ffloat w2, ffloat b);
FropsModel *NewRandomFropsModel();
void FreeFropsModel(FropsModel *model);
ffloat FropsModelPredict(const FropsModel *m, ffloat x, ffloat y);

#endif
