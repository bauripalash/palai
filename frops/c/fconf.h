#ifndef FROPS_CONFIG_H
#define FROPS_CONFIG_H

#include <stdbool.h>

typedef struct FropsConfig{
	int inputLen;
	int testLen;
	int inputMax;
	int testMax;
	int epoch;
	float learnRate;
	bool skipTraining;
	bool verboseMode;

	char loadPath[256];
	char savePath[256];
}FropsConfig;

FropsConfig * NewFropsConfig();
void FreeFropsConfig(FropsConfig * cf);

#endif
