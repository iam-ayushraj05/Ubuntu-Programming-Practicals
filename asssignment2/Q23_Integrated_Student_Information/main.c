/* Name: Ayush Raj | Registration No: 24E118A41 */
#include <stdio.h>
#include "student.h"

int main(void)
{
    Database db;
    int choice, roll;
    char name[40];
    float marks;
    printf("Name: Ayush Raj | Reg No: 24E118A41\n");
    if (!db_init(&db, 2)) { printf("Memory allocation failed!\n"); return 1; }

    do {
        printf("\n1.Add  2.Search  3.Display  4.Report  5.Exit\nChoice: ");
        if (scanf("%d", &choice) != 1) break;
        switch (choice) {
        case 1:
            printf("Enter roll, name, marks: ");
            if (scanf("%d %39s %f", &roll, name, &marks) == 3) db_add(&db, roll, name, marks);
            break;
        case 2: {
            printf("Enter roll to search: ");
            scanf("%d", &roll);
            Student *s = db_search(&db, roll);
            if (s) printf("Record found: %d %s %.1f\n", s->roll, s->name, s->marks);
            else   printf("Record not found.\n");
            break;
        }
        case 3: db_display(&db); break;
        case 4: if (!db_report(&db, "report.txt")) printf("Report failed (no records?).\n"); break;
        case 5: printf("Goodbye.\n"); break;
        default: printf("Invalid choice.\n");
        }
    } while (choice != 5);

    db_free(&db);
    return 0;
}
