/* Name: Ayush Raj | Registration No: 24E118A41 */
#include <stdio.h>
#include <string.h>
#include "sharedutils.h"

int main(void)
{
    char word[] = "AyushRaj";
    printf("Name: Ayush Raj | Reg No: 24E118A41\n");
    printf("is_prime(29)   = %d\n", is_prime(29));
    printf("max_of(14, 52) = %d\n", max_of(14, 52));
    reverse_string(word);
    printf("reversed name  = %s\n", word);
    return 0;
}
