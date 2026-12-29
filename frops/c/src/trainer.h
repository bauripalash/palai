#ifndef FROPS_TRAINER_H
#define FROPS_TRAINER_H

#include "fconf.h"
#include "ftypes.h"
#include "model.h"

typedef struct FAtom {
    ffloat x;
    ffloat y;
    ffloat expected;
} FAtom;

typedef struct FropsTrainer {
    const FropsConfig *config;
    fint inputLen;
    fint testLen;
    fint inputMax;
    fint testMax;
    fint epochs;
    ffloat learnRate;
    bool skipTraining;
    bool verboseMode;

    FAtom *inputs;
    FAtom *tests;

    FropsModel *model;
} FropsTrainer;

FropsTrainer *NewFropsTrainer(const FropsConfig *config);
FropsTrainer *NewFropsWTrainer(
    const FropsConfig *config, ffloat w1, ffloat w2, ffloat b
);
void FreeFropsTrainer(FropsTrainer *ft);
void FropsSetupData(FropsTrainer *ft);
void FropsTrainerTrain(FropsTrainer *ft);
void FropsTrainerTest(FropsTrainer *ft);
#endif
