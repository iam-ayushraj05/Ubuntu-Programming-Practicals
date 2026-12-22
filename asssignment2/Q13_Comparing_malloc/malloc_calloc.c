/* Name: Ayush Raj | Registration No: 24E118A41 */
#include <stdio.h>
#include <stdlib.h>
#define N 5

int main(void)
{
    int i;
    printf("Name: Ayush Raj | Reg No: 24E118A41\n");
    /* dirty the heap so malloc may return a block containing old data */
    int *tmp = malloc(N * sizeof(int));
    if (tmp) { for (i = 0; i < N; i++) tmp[i] = 99; free(tmp); }

    int *m = (int *)malloc(N * sizeof(int));
    int *c = (int *)calloc(N, sizeof(int));
    if (m == NULL || c == NULL) { printf("Allocation failed!\n"); free(m); free(c); return 1; }

    printf("malloc() block (not initialised): ");
    for (i = 0; i < N; i++) printf("%d ", m[i]);
    printf("\ncalloc() block (zero initialised): ");
    for (i = 0; i < N; i++) printf("%d ", c[i]);
    printf("\n");

    free(m); m = NULL;
    free(c); c = NULL;
    printf("Both blocks freed.\n");
    return 0;
}
