/* Run from the repository root as described in the accompanying README. */
#include <complex.h>
#include <fenv.h>
#include <math.h>
#include <stdio.h>
#include <string.h>

#pragma STDC FENV_ACCESS ON

static void root(const char *move, double complex start, double complex z)
{
    double complex r = csqrt(z);
    printf("%-18s (%+g,%+g)  equal=%d  root=(%+g,%+g)\n",
           move, creal(z), cimag(z), z == start, creal(r), cimag(r));
}

static void angle(double complex w)
{
    double theta = carg(-w);
    printf("(%+g,%+g)  angle of negative=%+.17g  sine of half=%+.17g\n",
           creal(w), cimag(w), theta, sin(0.5 * theta));
}

static void gamma_at(double x)
{
    volatile double t = x;
    double moved = t - 1.0;
    double direct = tgamma(moved);
    double via = tgamma(t) / moved;
    printf("x=%+a  moved=%+a  direct=%+g  via=%+g\n", x, moved, direct, via);
}

static int deal(int mode, const char *name)
{
    if (fesetround(mode)) {
        fprintf(stderr, "Cannot select %s rounding.\n", name);
        return 1;
    }
    puts(name);
    volatile double zero[] = {+0.0, -0.0};
    for (int side = 0; side < 2; ++side) {
        double complex z = CMPLX(-1.0, zero[side]);
        printf("Start at (-1,%+g)\n", cimag(z));
        root("real +0", z, z + zero[0]);
        for (int re = 0; re < 2; ++re) {
            for (int im = 0; im < 2; ++im) {
                double complex add = CMPLX(zero[re], zero[im]);
                char label[32];
                snprintf(label, sizeof label, "complex (%+g,%+g)", creal(add), cimag(add));
                root(label, z, z + add);
            }
        }
        double identity = -(zero[0] + zero[1]);
        root("computed zero", z, z + CMPLX(0.0, identity));
    }
    return 0;
}

int main(int argc, char **argv)
{
    if (argc == 2 && strcmp(argv[1], "deal") == 0)
        return deal(FE_TONEAREST, "nearest") || deal(FE_DOWNWARD, "downward");

    if (argc != 1) {
        fputs("Usage: zero [deal]\n", stderr);
        return 1;
    }
    if (fesetround(FE_TONEAREST)) {
        fputs("Cannot select round to nearest.\n", stderr);
        return 1;
    }

    /* Keep the operands of + in their original type domains. */
    volatile double complex z = CMPLX(-1.0, -0.0);
    volatile double real_zero = +0.0;
    volatile double complex upper = CMPLX(+0.0, +0.0);
    volatile double complex lower = CMPLX(+0.0, -0.0);
    root("unchanged", z, z);
    root("real +0", z, z + real_zero);
    root("complex (+0,+0)", z, z + upper);
    root("complex (+0,-0)", z, z + lower);

    volatile double complex north = CMPLX(INFINITY, +2.0);
    volatile double complex south = CMPLX(INFINITY, -2.0);
    double complex a = cproj(north), b = cproj(south);
    printf("\nProjected pair, equal=%d\n", a == b);
    angle(a);
    angle(b);
    puts("After adding complex (+0,+0)");
    angle(a + upper);
    angle(b + upper);

    puts("\nGamma at a translated argument");
    gamma_at(+0.0);
    gamma_at(-0.0);
    gamma_at(+0x1p-55);
    gamma_at(-0x1p-55);
    gamma_at(0.5);
    return 0;
}
