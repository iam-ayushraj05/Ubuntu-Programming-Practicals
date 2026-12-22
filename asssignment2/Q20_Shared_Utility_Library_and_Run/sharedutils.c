/* Name: Ayush Raj | Registration No: 24E118A41 */
#include <string.h>
#include "sharedutils.h"

int is_prime(int n)
{
    if (n < 2) return 0;
    for (int i = 2; i * i <= n; i++)
        if (n % i == 0) return 0;
    return 1;
}
int max_of(int a, int b) { return a > b ? a : b; }
void reverse_string(char *s)
{
    int i = 0, j = (int)strlen(s) - 1;
    while (i < j) { char t = s[i]; s[i++] = s[j]; s[j--] = t; }
}
