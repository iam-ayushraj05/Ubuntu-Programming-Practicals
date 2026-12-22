/* Name: Ayush Raj | Registration No: 24E118A41 */
#include <stdio.h>
#define MAX 10

int main(void)
{
    int n, marks[MAX], i, total = 0, high, low;
    float avg;
    printf("Name: Ayush Raj | Reg No: 24E118A41\n");
    printf("Enter number of subjects (1-%d): ", MAX);
    if (scanf("%d", &n) != 1 || n < 1 || n > MAX) {
        printf("Invalid number of subjects.\n");
        return 1;
    }
    for (i = 0; i < n; i++) {
        printf("Enter marks for subject %d (0-100): ", i + 1);
        if (scanf("%d", &marks[i]) != 1 || marks[i] < 0 || marks[i] > 100) {
            printf("Invalid marks entered!\n");
            return 1;
        }
    }
    high = low = marks[0];
    for (i = 0; i < n; i++) {
        total += marks[i];
        if (marks[i] > high) high = marks[i];
        if (marks[i] < low)  low = marks[i];
    }
    avg = (float)total / n;
    printf("\nTotal   = %d\nAverage = %.2f\nHighest = %d\nLowest  = %d\n", total, avg, high, low);
    return 0;
}
