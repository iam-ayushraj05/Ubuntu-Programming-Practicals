/* Name: Ayush Raj | Registration No: 24E118A41 */
#include <stdio.h>

extern int add_asm(int a, int b);

int main(void)
{
    int a = 25, b = 17;
    int r_asm = add_asm(a, b), r_c = a + b;
    printf("Name: Ayush Raj | Reg No: 24E118A41\n");
    printf("add_asm(%d, %d) = %d\n", a, b, r_asm);
    printf("C  result       = %d\n", r_c);
    printf("Verification    : %s\n", r_asm == r_c ? "PASSED (results match)" : "FAILED");
    return 0;
}
