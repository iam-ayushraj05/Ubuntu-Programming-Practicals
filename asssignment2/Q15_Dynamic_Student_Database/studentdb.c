/* Name: Ayush Raj | Registration No: 24E118A41 */
#include <stdio.h>
#include <stdlib.h>

typedef struct { int roll; char name[30]; float marks; } Student;

int main(void)
{
    int capacity = 2, size = 0, choice, roll;
    Student *db = malloc(capacity * sizeof(Student));
    printf("Name: Ayush Raj | Reg No: 24E118A41\n");
    if (db == NULL) { printf("Memory allocation failed!\n"); return 1; }

    do {
        printf("\n1.Insert  2.Search  3.Display  4.Exit\nChoice: ");
        if (scanf("%d", &choice) != 1) break;
        switch (choice) {
        case 1:
            if (size == capacity) {
                Student *tmp = realloc(db, 2 * capacity * sizeof(Student));
                if (tmp == NULL) { printf("Cannot grow database!\n"); break; }
                db = tmp; capacity *= 2;
                printf("[Capacity increased to %d]\n", capacity);
            }
            printf("Enter roll, name, marks: ");
            scanf("%d %29s %f", &db[size].roll, db[size].name, &db[size].marks);
            size++;
            printf("Record inserted.\n");
            break;
        case 2:
            printf("Enter roll to search: "); scanf("%d", &roll);
            {
                int found = 0;
                for (int i = 0; i < size; i++)
                    if (db[i].roll == roll) {
                        printf("Found: %d %s %.1f\n", db[i].roll, db[i].name, db[i].marks);
                        found = 1;
                    }
                if (!found) printf("Roll %d not found.\n", roll);
            }
            break;
        case 3:
            printf("Roll  Name        Marks\n");
            for (int i = 0; i < size; i++)
                printf("%-5d %-11s %.1f\n", db[i].roll, db[i].name, db[i].marks);
            break;
        case 4: printf("Exiting...\n"); break;
        default: printf("Invalid choice.\n");
        }
    } while (choice != 4);

    free(db);
    return 0;
}
