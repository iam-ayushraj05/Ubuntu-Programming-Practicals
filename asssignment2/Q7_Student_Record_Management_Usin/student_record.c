/* Name: Ayush Raj | Registration No: 24E118A41 */
#include <stdio.h>
#define SUBJ 3
#define MAXS 20

struct Student {
    int   roll;
    char  name[50];
    float marks[SUBJ];
    float total;
    float percentage;
};

void accept(struct Student *s)
{
    printf("Roll number : "); scanf("%d", &s->roll);
    printf("Name        : "); scanf(" %49[^\n]", s->name);
    printf("Marks in %d subjects: ", SUBJ);
    for (int i = 0; i < SUBJ; i++) scanf("%f", &s->marks[i]);
}

void calculate(struct Student *s)
{
    s->total = 0;
    for (int i = 0; i < SUBJ; i++) s->total += s->marks[i];
    s->percentage = s->total / SUBJ;
}

void display(const struct Student *s)
{
    printf("%-6d %-15s %7.2f %8.2f%%   %s\n", s->roll, s->name, s->total,
           s->percentage, s->percentage >= 40 ? "PASS" : "FAIL");
}

int main(void)
{
    struct Student st[MAXS];
    int n;
    printf("Name: Ayush Raj | Reg No: 24E118A41\n");
    printf("How many students? ");
    if (scanf("%d", &n) != 1 || n < 1 || n > MAXS) { printf("Invalid count.\n"); return 1; }
    for (int i = 0; i < n; i++) {
        printf("\n--- Student %d ---\n", i + 1);
        accept(&st[i]);
        calculate(&st[i]);
    }
    printf("\n%-6s %-15s %7s %9s   %s\n", "Roll", "Name", "Total", "Percent", "Result");
    for (int i = 0; i < n; i++) display(&st[i]);
    return 0;
}
