#ifndef FROPS_CONFIG_H
#define FROPS_CONFIG_H

#include <stdbool.h>
#include "ftypes.h"

typedef struct FropsConfig{
	fint inputLen;
	fint testLen;
	fint inputMax;
	fint testMax;
	fint epoch;
	ffloat learnRate;
	bool skipTraining;
	bool verboseMode;

	char loadPath[256];
	char savePath[256];
}FropsConfig;

FropsConfig * NewFropsConfig();
void FreeFropsConfig(FropsConfig * cf);

#endif
