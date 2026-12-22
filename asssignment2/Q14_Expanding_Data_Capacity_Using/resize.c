/* Name: Ayush Raj | Registration No: 24E118A41 */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

struct Record { int roll; char name[30]; };

int main(void)
{
    int capacity = 2, count = 0;
    struct Record *recs = malloc(capacity * sizeof *recs);
    printf("Name: Ayush Raj | Reg No: 24E118A41\n");
    if (recs == NULL) { printf("Memory allocation failed!\n"); return 1; }
    printf("Initial capacity = %d\n", capacity);

    while (1) {
        int roll; char name[30];
        printf("Enter roll and name (roll 0 to stop): ");
        if (scanf("%d", &roll) != 1 || roll == 0) break;
        if (scanf("%29s", name) != 1) break;

        if (count == capacity) {
            int newcap = capacity * 2;
            struct Record *tmp = realloc(recs, newcap * sizeof *recs);
            if (tmp == NULL) { printf("realloc failed! Existing data preserved.\n"); break; }
            recs = tmp;
            capacity = newcap;
            printf("  -> Capacity increased to %d (old data preserved)\n", capacity);
        }
        recs[count].roll = roll;
        strcpy(recs[count].name, name);
        count++;
    }

    printf("\nStored %d records (capacity %d):\n", count, capacity);
    for (int i = 0; i < count; i++) printf("%d  %s\n", recs[i].roll, recs[i].name);
    free(recs);
    return 0;
}
