/* Name: Ayush Raj | Registration No: 24E118A41 */
#include <stdio.h>
#include <stddef.h>

struct A { char c; int i; char d; };            /* poor order   */
struct B { int i; char c; char d; };            /* better order */
struct C { char c; double d; int i; };          /* poor order   */
struct D { double d; int i; char c; };          /* best order   */
struct __attribute__((packed)) E { char c; int i; char d; };   /* no padding */

int main(void)
{
    printf("Name: Ayush Raj | Reg No: 24E118A41\n");
    printf("\nStructure   sizeof   sum-of-members\n");
    printf("A (c,i,d)   %-8zu %zu\n", sizeof(struct A), sizeof(char) + sizeof(int) + sizeof(char));
    printf("B (i,c,d)   %-8zu %zu\n", sizeof(struct B), sizeof(int) + sizeof(char) + sizeof(char));
    printf("C (c,d,i)   %-8zu %zu\n", sizeof(struct C), sizeof(char) + sizeof(double) + sizeof(int));
    printf("D (d,i,c)   %-8zu %zu\n", sizeof(struct D), sizeof(double) + sizeof(int) + sizeof(char));
    printf("E packed    %-8zu %zu\n", sizeof(struct E), sizeof(char) + sizeof(int) + sizeof(char));

    printf("\nOffsets in struct A: c=%zu i=%zu d=%zu\n",
           offsetof(struct A, c), offsetof(struct A, i), offsetof(struct A, d));
    printf("Offsets in struct B: i=%zu c=%zu d=%zu\n",
           offsetof(struct B, i), offsetof(struct B, c), offsetof(struct B, d));
    printf("Offsets in struct C: c=%zu d=%zu i=%zu\n",
           offsetof(struct C, c), offsetof(struct C, d), offsetof(struct C, i));
    return 0;
}
