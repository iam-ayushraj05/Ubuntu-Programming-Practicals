/* Name: Ayush Raj | Registration No: 24E118A41 */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include "student.h"

int db_init(Database *db, int capacity)
{
    db->data = malloc(capacity * sizeof(Student));
    if (db->data == NULL) return 0;
    db->size = 0;
    db->capacity = capacity;
    return 1;
}

Student *db_search(const Database *db, int roll)
{
    for (int i = 0; i < db->size; i++)
        if (db->data[i].roll == roll) return &db->data[i];
    return NULL;
}

int db_add(Database *db, int roll, const char *name, float marks)
{
    if (marks < 0 || marks > 100) { printf("Invalid marks.\n"); return 0; }
    if (db_search(db, roll)) { printf("Duplicate roll number %d rejected.\n", roll); return 0; }
    if (db->size == db->capacity) {
        int newcap = db->capacity * 2;
        Student *tmp = realloc(db->data, newcap * sizeof(Student));
        if (tmp == NULL) { printf("Memory allocation failed.\n"); return 0; }
        db->data = tmp;
        db->capacity = newcap;
        printf("[Capacity increased to %d]\n", newcap);
    }
    Student *s = &db->data[db->size++];
    s->roll = roll;
    strncpy(s->name, name, sizeof(s->name) - 1);
    s->name[sizeof(s->name) - 1] = '\0';
    s->marks = marks;
    printf("Record added.\n");
    return 1;
}

void db_display(const Database *db)
{
    printf("%-6s %-15s %s\n", "Roll", "Name", "Marks");
    for (int i = 0; i < db->size; i++)
        printf("%-6d %-15s %.1f\n", db->data[i].roll, db->data[i].name, db->data[i].marks);
}

int db_report(const Database *db, const char *filename)
{
    if (db->size == 0) return 0;
    FILE *fp = fopen(filename, "w");
    if (fp == NULL) return 0;
    float sum = 0;
    const Student *hi = &db->data[0], *lo = &db->data[0];
    for (int i = 0; i < db->size; i++) {
        sum += db->data[i].marks;
        if (db->data[i].marks > hi->marks) hi = &db->data[i];
        if (db->data[i].marks < lo->marks) lo = &db->data[i];
    }
    fprintf(fp, "STUDENT REPORT (prepared by Ayush Raj, 24E118A41)\n");
    fprintf(fp, "Total students : %d\n", db->size);
    fprintf(fp, "Average marks  : %.2f\n", sum / db->size);
    fprintf(fp, "Highest        : %s (%.1f)\n", hi->name, hi->marks);
    fprintf(fp, "Lowest         : %s (%.1f)\n", lo->name, lo->marks);
    fclose(fp);
    printf("Report written to %s\n", filename);
    return 1;
}

void db_free(Database *db)
{
    free(db->data);
    db->data = NULL;
    db->size = db->capacity = 0;
}
