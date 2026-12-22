/* Name: Ayush Raj | Registration No: 24E118A41 */
#include <stdio.h>

void raise_by_value(float salary)
{
    salary = salary * 1.10f;
    printf("  Inside raise_by_value  : salary = %.2f\n", salary);
}

void raise_by_pointer(float *salary)
{
    *salary = *salary * 1.10f;
    printf("  Inside raise_by_pointer: salary = %.2f\n", *salary);
}

void swap_salaries(float *a, float *b)
{
    float temp = *a;
    *a = *b;
    *b = temp;
}

int main(void)
{
    float s1 = 30000.0f, s2 = 45000.0f;
    printf("Name: Ayush Raj | Reg No: 24E118A41\n");
    printf("Initial salaries: s1 = %.2f, s2 = %.2f\n\n", s1, s2);

    printf("Calling raise_by_value(s1):\n");
    raise_by_value(s1);
    printf("  After call, s1 = %.2f  (unchanged)\n\n", s1);

    printf("Calling raise_by_pointer(&s1):\n");
    raise_by_pointer(&s1);
    printf("  After call, s1 = %.2f  (modified)\n\n", s1);

    swap_salaries(&s1, &s2);
    printf("After swap_salaries(&s1, &s2): s1 = %.2f, s2 = %.2f\n", s1, s2);
    return 0;
}
