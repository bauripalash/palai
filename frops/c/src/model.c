#include "model.h"
#include "alloc.h"
#include "utils.h"

FropsModel *NewFropsModel(ffloat w1, ffloat w2, ffloat b) {
    FropsModel *model = PCreate(FropsModel);
    if (model == NULL) {
        return NULL;
    }

    model->w1 = w1;
    model->w2 = w2;
    model->b = b;
    return model;
}
FropsModel *NewRandomFropsModel() {
    return NewFropsModel(GetRandomFloat(), GetRandomFloat(), GetRandomFloat());
}

void FreeFropsModel(FropsModel *model) {
    if (model == NULL) return;
    PFree(model);
}
ffloat FropsModelPredict(const FropsModel *m, ffloat x, ffloat y) {
    return m->w1 * x + m->w2 * y + m->b;
}
