#include "utils.h"
#include "external/zrand.h"
#include <stdlib.h>

ffloat GetRandomFloat() { return (ffloat)zrand_f32(); }

fint GetRandomIntUniform(fint min, fint max) {
    return (fint)zrand_range(min, max);
}
