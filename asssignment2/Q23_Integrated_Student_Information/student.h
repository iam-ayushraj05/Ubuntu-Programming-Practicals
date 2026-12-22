/* Name: Ayush Raj | Registration No: 24E118A41 */
#ifndef STUDENT_H
#define STUDENT_H

typedef struct { int roll; char name[40]; float marks; } Student;
typedef struct { Student *data; int size; int capacity; } Database;

int      db_init(Database *db, int capacity);
int      db_add(Database *db, int roll, const char *name, float marks);
Student *db_search(const Database *db, int roll);
void     db_display(const Database *db);
int      db_report(const Database *db, const char *filename);
void     db_free(Database *db);

#endif
