#include "fconf.h"
#include <stdio.h>

int main(int argc, char **argv) {
    FropsConfig *conf = NewFropsConfig();
    printf("FropsConfig: '%s'\n", conf->loadPath);
    FreeFropsConfig(conf);
    return 0;
}
