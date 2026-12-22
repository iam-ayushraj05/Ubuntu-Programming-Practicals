/* Name: Ayush Raj | Registration No: 24E118A41 */
#include "math.h"

int add(int a, int b)      { return a + b; }
int multiply(int a, int b) { return a * b; }
long factorial(int n)
{
    long f = 1;
    for (int i = 2; i <= n; i++) f *= i;
    return f;
}
