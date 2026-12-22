/* Name: Ayush Raj | Registration No: 24E118A41 */
#include <stdio.h>

int main(void)
{
    int readings[] = {42, 17, 88, 5, 63, 29, 71, 54, 12, 90};
    int n = sizeof(readings) / sizeof(readings[0]);
    int *p = readings, *end = readings + n;
    int sum = 0, min = *p, max = *p;
    printf("Name: Ayush Raj | Reg No: 24E118A41\n");
    printf("Readings (via *(readings + i)): ");
    for (int i = 0; i < n; i++) printf("%d ", *(readings + i));
    printf("\n");

    for (; p < end; p++) {
        sum += *p;
        if (*p < min) min = *p;
        if (*p > max) max = *p;
    }
    printf("Sum     = %d\nAverage = %.2f\nMinimum = %d\nMaximum = %d\n",
           sum, (float)sum / n, min, max);
    return 0;
}
