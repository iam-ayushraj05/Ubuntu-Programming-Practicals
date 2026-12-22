/* Name: Ayush Raj | Registration No: 24E118A41 */
#include <stdio.h>

extern int fast_add(int a, int b);      /* implemented in fastadd.s */

float average(int total, int count)
{
    float avg = (float)total / count;   /* FIX: cast to float */
    return avg;
}

int main(void)
{
    int data[4] = {10, 20, 30, 45}, total = 0;
    printf("Name: Ayush Raj | Reg No: 24E118A41\n");
    for (int i = 0; i < 4; i++) total = fast_add(total, data[i]);
    printf("Total   = %d\n", total);
    printf("Average = %.2f   (expected 26.25)\n", average(total, 4));
    return 0;
}
