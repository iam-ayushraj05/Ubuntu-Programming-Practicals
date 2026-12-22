/* Name: Ayush Raj | Registration No: 24E118A41 */
#include <stdio.h>

int square(int x)
{
    int result = x * x;
    printf("Inside square(): x = %d  (address of x      = %p)\n", x, (void *)&x);
    printf("Inside square(): result = %d (address of result = %p)\n", result, (void *)&result);
    return result;
}

int main(void)
{
    int num = 5, res;
    printf("Name: Ayush Raj | Reg No: 24E118A41\n");
    printf("In main(): num = %d (address of num = %p)\n", num, (void *)&num);
    res = square(num);
    printf("In main(): square(%d) = %d\n", num, res);
    return 0;
}
