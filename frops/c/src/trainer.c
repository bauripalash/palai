#include "trainer.h"
#include "alloc.h"
#include "external/stb_ds.h"
#include "ftypes.h"
#include "model.h"
#include "utils.h"
#include <math.h>
#include <stdio.h>

static void pushRandomAtom(FAtom *a, ffloat x, ffloat y, ffloat ex);

FropsTrainer *NewFropsTrainer(const FropsConfig *config) {
    if (config == NULL) {
        return NULL;
    }

    FropsTrainer *ft = PCreate(FropsTrainer);
    if (ft == NULL) {
        return NULL;
    }

    ft->config = config;
    ft->inputLen = config->inputLen;
    ft->testLen = config->testLen;
    ft->inputMax = config->inputMax;
    ft->testMax = config->testMax;
    ft->epochs = config->epochs;
    ft->learnRate = config->learnRate;
    ft->skipTraining = config->skipTraining;
    ft->verboseMode = config->verboseMode;

    ft->inputs = NULL;
    ft->tests = NULL;

    ft->model =
        NewFropsModel(GetRandomFloat(), GetRandomFloat(), GetRandomFloat());

    if (ft->model == NULL) {
        PFree(ft);
        return NULL;
    }

    arrsetcap(ft->inputs, config->inputLen);
    arrsetcap(ft->tests, config->testLen);

    return ft;
}

FropsTrainer *NewFropsWTrainer(
    const FropsConfig *config, ffloat w1, ffloat w2, ffloat b
) {
    if (config == NULL) {
        return NULL;
    }

    FropsTrainer *ft = NewFropsTrainer(config);
    if (ft == NULL) {
        return NULL;
    }

    ft->model->w1 = w1;
    ft->model->w2 = w2;
    ft->model->b = b;

    return ft;
}
void FreeFropsTrainer(FropsTrainer *ft) {
    if (ft == NULL) return;
    if (ft->model != NULL) {
        FreeFropsModel(ft->model);
    }
    arrfree(ft->inputs);
    arrfree(ft->tests);
    PFree(ft);
}

static void pushRandomAtom(FAtom *a, ffloat x, ffloat y, ffloat ex) {
    arrput(a, ((FAtom){x, y, ex}));
}

static void genTestTrainData(FropsTrainer *ft) {
    for (fint i = 0; i < ft->inputLen; i++) {
        ffloat xi = (ffloat)GetRandomIntUniform(0, ft->inputMax);
        ffloat yi = (ffloat)GetRandomIntUniform(0, ft->inputMax);
        ffloat ex = xi + yi;
        pushRandomAtom(ft->inputs, xi, yi, ex);
    }

    for (fint i = 0; i < ft->testLen; i++) {
        ffloat xi = (ffloat)GetRandomIntUniform(0, ft->testMax);
        ffloat yi = (ffloat)GetRandomIntUniform(0, ft->testMax);
        ffloat ex = xi + yi;
        pushRandomAtom(ft->tests, xi, yi, ex);
    }
}

static ffloat trainSingle(
    FropsTrainer *ft,
    ffloat x,
    ffloat y,
    ffloat ex,
    ffloat *gw1,
    ffloat *gw2,
    ffloat *gb
) {
    ffloat predicted = FropsModelPredict(ft->model, x, y);
    ffloat err = predicted - ex;
    ffloat loss = powf(err, 2);

    if (gw1 != NULL) *gw1 = 2 * err * x;
    if (gw2 != NULL) *gw2 = 2 * err * y;
    if (gb != NULL) *gb = 2 * err;

    return loss;
}

static ffloat trainEpoch(FropsTrainer *ft) {
    ffloat loss = 0.0;
    ffloat dw1 = 0.0;
    ffloat dw2 = 0.0;
    ffloat db = 0.0;

    for (fint i = 0; i < ft->inputLen; i++) {
        FAtom *atm = &ft->inputs[i];
        ffloat w1, w2, b = 0;
        ffloat tloss =
            trainSingle(ft, atm->x, atm->y, atm->expected, &w1, &w2, &b);
        dw1 += w1;
        dw2 += w2;
        db += b;
        loss += tloss;
    }

    ffloat ni = (ffloat)ft->inputLen;

    if (ni != 0) {
        dw1 /= ni;
        dw2 /= ni;
        db /= ni;

        ft->model->w1 -= ft->learnRate * dw1;
        ft->model->w2 -= ft->learnRate * dw2;
        ft->model->b -= ft->learnRate * db;

        return loss / ni;
    } else {
        return 0;
    }
}

void FropsSetupData(FropsTrainer *ft) { genTestTrainData(ft); }

void FropsTrainerTrain(FropsTrainer *ft) {
    if (ft->skipTraining) {
        return;
    }

    for (fint i = 0; i < ft->epochs; i++) {
        trainEpoch(ft);
    }
}

void FropsTrainerTest(FropsTrainer *ft) {
    for (fint i = 0; i < ft->testLen; i++) {
        FAtom *atom = &ft->tests[i];
        printf(
            "[+] %0.f + %0.f = %f | correct = %f\n", atom->x, atom->y,
            FropsModelPredict(ft->model, atom->x, atom->y), atom->expected
        );
    }
}
