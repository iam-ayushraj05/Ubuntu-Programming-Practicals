/* Name: Ayush Raj | Registration No: 24E118A41 */
#include <stdio.h>
#include <stdlib.h>

int main(void)
{
    int n, *ptr, sum = 0, min, max;
    printf("Name: Ayush Raj | Reg No: 24E118A41\n");
    printf("How many readings? ");
    if (scanf("%d", &n) != 1 || n <= 0) { printf("Invalid number of readings.\n"); return 1; }

    ptr = (int *)malloc(n * sizeof(int));
    if (ptr == NULL) { printf("Memory allocation failed!\n"); return 1; }

    printf("Enter %d readings: ", n);
    for (int i = 0; i < n; i++) scanf("%d", &ptr[i]);

    min = max = ptr[0];
    for (int i = 0; i < n; i++) {
        sum += ptr[i];
        if (ptr[i] < min) min = ptr[i];
        if (ptr[i] > max) max = ptr[i];
    }
    printf("Sum = %d, Average = %.2f, Min = %d, Max = %d\n", sum, (float)sum / n, min, max);

    free(ptr);
    ptr = NULL;
    printf("Memory released successfully.\n");
    return 0;
}
