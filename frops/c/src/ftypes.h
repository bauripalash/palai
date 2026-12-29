#ifndef FROPS_TYPES_H
#define FROPS_TYPES_H

#include <stdint.h>

#if defined(_MSC_VER)
    #define finline __forceinline
#elif defined(__clang__)
    #if defined(__has_attribute) && __has_attribute(always_inline)
        #define finline inline __attribute__((always_inline))
    #else
        #define finline inline
    #endif
#elif defined(__GNUC__)
    #define finline inline __attribute__((always_inline))
#else
    #define finline inline
#endif

typedef uint32_t fint;
typedef uint32_t fuint;
typedef float ffloat;

#endif

