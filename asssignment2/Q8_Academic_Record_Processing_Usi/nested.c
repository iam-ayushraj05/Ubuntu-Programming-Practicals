/* Name: Ayush Raj | Registration No: 24E118A41 */
#include <stdio.h>

struct Date    { int day, month, year; };
struct Student { int roll; char name[40]; struct Date dob; float marks; };

void display_student(const struct Student *s)
{
    printf("Roll: %d | Name: %-12s | DOB: %02d/%02d/%04d | Marks: %.1f\n",
           s->roll, s->name, s->dob.day, s->dob.month, s->dob.year, s->marks);
}

void display_all(const struct Student s[], int n)
{
    for (int i = 0; i < n; i++) display_student(&s[i]);
}

int search(const struct Student s[], int n, int roll)
{
    for (int i = 0; i < n; i++)
        if (s[i].roll == roll) return i;
    return -1;
}

int main(void)
{
    struct Student list[] = {
        {101, "Ayush Raj", {15, 8, 2005}, 88.5f},
        {102, "Ravi Kumar", {2, 3, 2004}, 76.0f},
        {103, "Meena Das", {27, 11, 2005}, 91.0f},
        {104, "Sita Nayak", {9, 1, 2004}, 67.5f}
    };
    int n = sizeof(list) / sizeof(list[0]), roll, pos;
    printf("Name: Ayush Raj | Reg No: 24E118A41\n");
    printf("\nAll student records:\n");
    display_all(list, n);
    printf("\nEnter roll number to search: ");
    if (scanf("%d", &roll) != 1) return 1;
    pos = search(list, n, roll);
    if (pos >= 0) { printf("Record found:\n"); display_student(&list[pos]); }
    else printf("Roll number %d not found.\n", roll);
    return 0;
}
