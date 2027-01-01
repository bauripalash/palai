#include "fconf.h"
#include "alloc.h"
#include "defaults.h"
#include <string.h>

FropsConfig *NewFropsConfig() {
    FropsConfig *conf = PCreate(FropsConfig);

    if (conf == NULL) {
        return NULL;
    }

    conf->inputLen = FROPS_DEF_INPUT_LEN;
    conf->testLen = FROPS_DEF_TEST_LEN;
    conf->inputMax = FROPS_DEF_INPUT_MAX;
    conf->testMax = FROPS_DEF_TEST_MAX;
    conf->epochs = FROPS_DEF_EPOCH;
    conf->learnRate = (ffloat)FROPS_DEF_LEARN_RATE;

    conf->skipTraining = false;
    conf->verboseMode = false;

    strcpy(conf->loadPath, "");
    strcpy(conf->savePath, "");

    return conf;
}
void FreeFropsConfig(FropsConfig *cf) {
    if (cf == NULL) return;
    PFree(cf);
}
