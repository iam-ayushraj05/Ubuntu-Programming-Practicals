/* Name: Ayush Raj | Registration No: 24E118A41 */
#include "mathutils.h"

int square(int n) { return n * n; }
int cube(int n)   { return n * n * n; }
int gcd(int a, int b)
{
    while (b != 0) { int t = b; b = a % b; a = t; }
    return a;
}
long factorial(int n)
{
    long f = 1;
    for (int i = 2; i <= n; i++) f *= i;
    return f;
}
