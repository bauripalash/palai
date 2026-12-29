#ifndef FROPS_CONFIG_H
#define FROPS_CONFIG_H

#include "ftypes.h"
#include <stdbool.h>

typedef struct FropsConfig {
    fint inputLen;
    fint testLen;
    fint inputMax;
    fint testMax;
    fint epochs;
    ffloat learnRate;
    bool skipTraining;
    bool verboseMode;

    char loadPath[256];
    char savePath[256];
} FropsConfig;

FropsConfig *NewFropsConfig();
void FreeFropsConfig(FropsConfig *cf);

#endif
