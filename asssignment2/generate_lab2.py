# Name: Ayush Raj | Registration No: 24E118A41
import os, shutil, subprocess, shlex, platform
from docx import Document
from docx.shared import Pt, Inches, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH, WD_BREAK
from docx.enum.table import WD_ROW_HEIGHT_RULE
from docx.oxml.ns import qn
from docx.oxml import OxmlElement

NAME = "Ayush Raj"
REG = "24E118A41"
BASE = os.path.expanduser("~/SPU_Lab2_Ayush_Raj")

def fx(s):
    return (s.replace("@@C@@", "/* Name: %s | Registration No: %s */" % (NAME, REG))
             .replace("@@B@@", "# Name: %s | Registration No: %s" % (NAME, REG))
             .replace("@@P@@", 'printf("Name: %s | Reg No: %s\\n");' % (NAME, REG))
             .replace("@@E@@", 'echo "Name: %s | Reg No: %s"' % (NAME, REG))
             .replace("@@T@@", "\t"))

EXPS = []
def add(eid, title, aim, problem, algo, explain, files, cmds):
    EXPS.append(dict(id=eid, title=title, aim=aim, problem=problem, algo=algo,
                     explain=explain, files={k: fx(v).strip("\n") + "\n" for k, v in files.items()}, cmds=cmds))

# ---------------------------------------------------------------- E1
add("E1", "Hello World and the Stages of C Program Execution",
 "To write a C program that prints \"Hello, World!\" and to study the stages of execution: editing, compiling, linking and running.",
 "Write a C program to print \"Hello, World!\". Explain each stage of its execution: editing, compiling, linking, and running.",
 ["Start.", "Include the header file stdio.h.", "Define the main() function.", "Print the name and registration number using printf().", "Print \"Hello, World!\" using printf().", "Return 0 and stop."],
 ["Editing: the source file hello.c is typed in a text editor (nano / gedit / vim).",
  "Preprocessing (gcc -E): #include and #define lines are expanded and comments removed; output is hello.i.",
  "Compiling (gcc -S): the preprocessed code is translated into assembly language (hello.s).",
  "Assembling (gcc -c): the assembler converts hello.s into machine code stored in the object file hello.o.",
  "Linking: the linker joins hello.o with the C library (libc) containing printf() and creates the executable 'hello'.",
  "Running (./hello): the loader copies the program into memory and the CPU starts executing main()."],
 {"hello.c": r'''
@@C@@
#include <stdio.h>

int main(void)
{
    @@P@@
    printf("Hello, World!\n");
    return 0;
}
'''},
 ["gcc -E hello.c -o hello.i", "wc -l hello.i", "gcc -S hello.i -o hello.s", "gcc -c hello.s -o hello.o",
  "gcc hello.o -o hello", "file hello.o hello", "ls -l hello*", "./hello"])

# ---------------------------------------------------------------- E2
add("E2", "Printing Name and Roll Number; Using the gcc -o Option",
 "To write a C program that prints the student's name and roll number and to compile it with different executable names using the -o option of GCC.",
 "Create a C program that prints your name and roll number. Compile it using GCC with different executable names using the -o option.",
 ["Start.", "Include stdio.h.", "In main(), print the name and registration number.", "Compile the same source three times with different -o names.", "Run each executable and verify the output is identical."],
 ["By default gcc names the executable a.out. The -o option lets us choose any output file name.",
  "The same source file can therefore produce several differently named executables."],
 {"name.c": r'''
@@C@@
#include <stdio.h>

int main(void)
{
    printf("Name        : Ayush Raj\n");
    printf("Roll/Reg No : 24E118A41\n");
    return 0;
}
'''},
 ["gcc name.c", "ls a.out", "gcc name.c -o name_prog", "gcc name.c -o ayush_raj", "gcc -Wall name.c -o reg_24E118A41",
  "./a.out", "./name_prog", "./ayush_raj", "./reg_24E118A41", "ls -l a.out name_prog ayush_raj reg_24E118A41"])

# ---------------------------------------------------------------- Q1
add("Q1", "System Resource Monitoring (Bash)",
 "To develop a Bash script that displays the username, hostname, date/time, memory usage and disk utilization and saves them to a report file.",
 "A system administrator needs to monitor Linux system information before deploying an application. Develop a Bash script to display the username, hostname, date and time, memory usage, and disk utilization, and save the results to a report file.",
 ["Start.", "Create a report file name that contains the current timestamp.", "Write the username (whoami), hostname and date/time into the report.", "Append memory usage using the free command.", "Append disk utilization using the df command.", "Display the report on screen with cat and print the file name.", "Stop."],
 ["whoami, hostname and date are standard commands that give user, machine and time information.",
  "free -h shows RAM/swap usage; df -h shows disk usage of mounted file systems in human-readable form.",
  "The { ...; } > file construct redirects the output of a whole group of commands into one file."],
 {"sysmon.sh": r'''
#!/bin/bash
@@B@@
REPORT="system_report_$(date +%Y%m%d_%H%M%S).txt"
{
    echo "========== SYSTEM RESOURCE REPORT =========="
    @@E@@
    echo "Username   : $(whoami)"
    echo "Hostname   : $(hostname)"
    echo "Date & Time: $(date '+%d-%m-%Y %H:%M:%S')"
    echo
    echo "---------- Memory Usage ----------"
    free -h
    echo
    echo "---------- Disk Utilization ----------"
    df -h
} > "$REPORT"
cat "$REPORT"
echo
echo "Report saved in file: $REPORT"
'''},
 ["chmod +x sysmon.sh", "./sysmon.sh", "ls -l system_report_*.txt"])

# ---------------------------------------------------------------- Q2
add("Q2", "Automated Backup Management (Bash)",
 "To develop a Bash script that creates timestamped backups, verifies the copy and handles missing directories and backup failures.",
 "A department stores important academic documents in a Linux directory and requires daily backups. Develop a Bash script to create timestamped backups, verify successful copying, and handle missing directories or backup failures.",
 ["Start; read the source directory (and optional backup directory) from the command line.", "If no argument is given, print usage and exit with status 1.", "If the source directory does not exist, print an error and exit with status 2.", "Create the backup directory if needed (exit 3 on failure).", "Copy the source to a folder named backup_<name>_<timestamp>.", "Verify the copy using diff -r; report SUCCESS or exit with an error code.", "Stop."],
 ["Exit status 0 means success; any non-zero value means failure, so the calling program or cron job can detect problems.",
  "Timestamps (date +%Y%m%d_%H%M%S) keep each daily backup unique.",
  "diff -r compares two directory trees and is used here to verify the backup."],
 {"backup.sh": r'''
#!/bin/bash
@@B@@
@@E@@
SRC="$1"
DEST="${2:-$HOME/backups}"

if [ -z "$SRC" ]; then
    echo "Usage: $0 <source_dir> [backup_dir]"; exit 1
fi
if [ ! -d "$SRC" ]; then
    echo "ERROR: Source directory '$SRC' does not exist."; exit 2
fi
mkdir -p "$DEST" || { echo "ERROR: Cannot create backup directory '$DEST'."; exit 3; }

STAMP=$(date +%Y%m%d_%H%M%S)
TARGET="$DEST/backup_$(basename "$SRC")_$STAMP"

if cp -r "$SRC" "$TARGET"; then
    if diff -r "$SRC" "$TARGET" > /dev/null; then
        echo "SUCCESS: Backup verified -> $TARGET"; exit 0
    else
        echo "ERROR: Verification failed - backup differs from source."; exit 4
    fi
else
    echo "ERROR: Backup copy failed."; exit 5
fi
'''},
 ["mkdir -p academic_docs", "echo 'Syllabus 2026' > academic_docs/syllabus.txt", "echo 'Marks sheet' > academic_docs/marks.txt",
  "chmod +x backup.sh", "./backup.sh academic_docs ./backups; echo \"Exit status: $?\"",
  "./backup.sh missing_dir ./backups; echo \"Exit status: $?\"", "./backup.sh; echo \"Exit status: $?\"", "ls backups"])

# ---------------------------------------------------------------- Q3
add("Q3", "Server Log Analysis (Bash)",
 "To write a Bash script that counts error messages in a log file, extracts the error entries and generates a summary report with input validation.",
 "A server administrator needs to identify recurring errors from application log files. Write a Bash script to count error messages, extract relevant log entries, and generate a summary report with appropriate input validation.",
 ["Start; accept the log file name as an argument.", "Validate: argument given, file exists, readable and not empty.", "Count total lines, ERROR lines and WARNING lines using grep -c.", "Extract all ERROR lines into errors_extracted.txt.", "Find recurring errors using cut | sort | uniq -c | sort -rn.", "Write and display summary_report.txt.", "Stop."],
 ["grep searches for patterns; grep -c counts matching lines.",
  "sort | uniq -c | sort -rn is the standard pipeline for finding the most frequent lines.",
  "Validation tests: -f (is a file), -r (readable), -s (non-empty)."],
 {"sample.log": r'''
2026-12-01 10:15:32 INFO Server started
2026-12-01 10:16:01 ERROR Database connection failed
2026-12-01 10:17:45 WARNING Disk usage above 80%
2026-12-01 10:18:12 ERROR Timeout while calling payment service
2026-12-01 10:19:30 ERROR Database connection failed
2026-12-01 10:20:05 INFO User login successful
2026-12-01 10:21:44 ERROR Database connection failed
2026-12-01 10:22:10 WARNING High memory usage
2026-12-01 10:23:59 ERROR File not found: config.yaml
2026-12-01 10:24:30 ERROR Timeout while calling payment service
2026-12-01 10:25:00 INFO Backup completed
''',
  "log_analyzer.sh": r'''
#!/bin/bash
@@B@@
@@E@@
LOG="$1"

if [ $# -ne 1 ]; then echo "Usage: $0 <logfile>"; exit 1; fi
if [ ! -f "$LOG" ]; then echo "ERROR: '$LOG' is not a file / does not exist."; exit 2; fi
if [ ! -r "$LOG" ]; then echo "ERROR: '$LOG' is not readable."; exit 3; fi
if [ ! -s "$LOG" ]; then echo "ERROR: '$LOG' is empty."; exit 4; fi

TOTAL=$(wc -l < "$LOG")
ERRORS=$(grep -c "ERROR" "$LOG")
WARNS=$(grep -c "WARNING" "$LOG")
grep "ERROR" "$LOG" > errors_extracted.txt

{
    echo "========== LOG SUMMARY REPORT =========="
    echo "Log file        : $LOG"
    echo "Total lines     : $TOTAL"
    echo "ERROR messages  : $ERRORS"
    echo "WARNING messages: $WARNS"
    echo "--- Recurring errors (count  message) ---"
    grep "ERROR" "$LOG" | cut -d' ' -f4- | sort | uniq -c | sort -rn
    echo "Error entries saved in: errors_extracted.txt"
} | tee summary_report.txt
'''},
 ["chmod +x log_analyzer.sh", "./log_analyzer.sh sample.log", "cat errors_extracted.txt", "./log_analyzer.sh nofile.log; echo \"Exit status: $?\"",
  "./log_analyzer.sh; echo \"Exit status: $?\"", "touch empty.log; ./log_analyzer.sh empty.log; echo \"Exit status: $?\""])

# ---------------------------------------------------------------- Q4
add("Q4", "Shell Script Troubleshooting (Bash)",
 "To demonstrate syntax checking, execution tracing, exit-status verification and error handling in shell scripts.",
 "A scheduled shell script terminates unexpectedly during execution. Develop and test a script demonstrating syntax checking, execution tracing, exit-status verification, and error handling to identify and resolve common failures.",
 ["Write a script with a deliberate syntax error (missing fi).", "Check it with bash -n (no execution) and read the error.", "Write a corrected script with a trap on ERR and exit-status checks.", "Trace the script with bash -x to see every command executed.", "Check $? after a failing command and handle it with if/else.", "Show set -e to stop a script at the first failure."],
 ["bash -n checks syntax only; bash -x prints each command (prefixed with +) before running it.",
  "$? holds the exit status of the last command (0 = success).",
  "trap 'commands' ERR runs when a command fails; set -e aborts the script on the first error.",
  "Common failures: missing fi/done, missing files, wrong permissions, unquoted variables."],
 {"broken.sh": r'''
#!/bin/bash
@@B@@
@@E@@
NUM=5
if [ $NUM -gt 3 ]; then
    echo "Number is greater than 3"
echo "Script finished"
''',
  "debug_demo.sh": r'''
#!/bin/bash
@@B@@
@@E@@
trap 'echo "TRAP: a command failed near line $LINENO"' ERR

echo "Step 1: copying a file that does not exist (will fail)"
cp missing_file.txt /tmp/
echo "Exit status of cp = $?"

echo "Step 2: handling the failure properly"
if ! cp missing_file.txt /tmp/ 2>/dev/null; then
    echo "Handled: file missing, creating it now"
    touch missing_file.txt
fi
cp missing_file.txt /tmp/ && echo "Copy succeeded after fix"
rm -f missing_file.txt /tmp/missing_file.txt
echo "Script completed"
exit 0
'''},
 ["chmod +x broken.sh debug_demo.sh", "bash -n broken.sh; echo \"Syntax check exit status: $?\"", "bash -n debug_demo.sh; echo \"Syntax check exit status: $?\"",
  "bash -x debug_demo.sh 2>&1 | head -30", "./debug_demo.sh; echo \"Final exit status: $?\"",
  "bash -c 'set -e; echo before; false; echo not_reached'; echo \"Exit status with set -e: $?\""])

# ---------------------------------------------------------------- Q5
add("Q5", "Student Marks Analysis (C)",
 "To develop a C program that calculates the total, average, highest and lowest marks of a student in multiple subjects and to validate it with test cases.",
 "A faculty member needs to analyze students' marks in multiple subjects. Develop a C program using GCC to calculate the total, average, highest, and lowest marks, and validate the program using suitable test cases.",
 ["Start; read the number of subjects n (1 to 10).", "Read n marks and validate each (0 to 100).", "Set highest = lowest = first mark; total = 0.", "Loop over all marks: add to total, update highest and lowest.", "average = total / n.", "Print total, average, highest, lowest. Stop."],
 ["Test cases: (1) normal data, (2) all marks equal, (3) boundary values 0 and 100, (4) invalid mark, (5) invalid subject count.",
  "Casting (float)total / n avoids integer division."],
 {"marks.c": r'''
@@C@@
#include <stdio.h>
#define MAX 10

int main(void)
{
    int n, marks[MAX], i, total = 0, high, low;
    float avg;
    @@P@@
    printf("Enter number of subjects (1-%d): ", MAX);
    if (scanf("%d", &n) != 1 || n < 1 || n > MAX) {
        printf("Invalid number of subjects.\n");
        return 1;
    }
    for (i = 0; i < n; i++) {
        printf("Enter marks for subject %d (0-100): ", i + 1);
        if (scanf("%d", &marks[i]) != 1 || marks[i] < 0 || marks[i] > 100) {
            printf("Invalid marks entered!\n");
            return 1;
        }
    }
    high = low = marks[0];
    for (i = 0; i < n; i++) {
        total += marks[i];
        if (marks[i] > high) high = marks[i];
        if (marks[i] < low)  low = marks[i];
    }
    avg = (float)total / n;
    printf("\nTotal   = %d\nAverage = %.2f\nHighest = %d\nLowest  = %d\n", total, avg, high, low);
    return 0;
}
'''},
 ["gcc -Wall -Wextra marks.c -o marks", "printf '5\\n78 85 92 67 88\\n' | ./marks", "printf '3\\n50 50 50\\n' | ./marks",
  "printf '2\\n0 100\\n' | ./marks", "printf '3\\n40 150 60\\n' | ./marks", "printf '0\\n' | ./marks"])

# ---------------------------------------------------------------- Q6
add("Q6", "Modular Calculator Using Functions (C)",
 "To implement a command-line calculator using user-defined functions, parameter passing, return values and division-by-zero handling.",
 "A software team requires a command-line calculator supporting addition, subtraction, multiplication, and division. Implement the calculator using user-defined functions, appropriate parameter passing, return values, and division-by-zero handling.",
 ["Start; read: num1 operator num2.", "Use switch on the operator.", "Call add(), subtract(), multiply() (pass by value, return the result).", "For '/', call divide(a, b, &result): if b == 0 return 0 (error), else store a/b through the pointer and return 1.", "Print the result or an error message. Stop."],
 ["Parameters a and b are passed by value; the answer is returned with return.",
  "divide() returns a status code and sends the result back through a pointer, so errors can be reported separately from valid answers."],
 {"calculator.c": r'''
@@C@@
#include <stdio.h>

double add(double a, double b)      { return a + b; }
double subtract(double a, double b) { return a - b; }
double multiply(double a, double b) { return a * b; }

/* returns 1 on success, 0 if division by zero */
int divide(double a, double b, double *result)
{
    if (b == 0) return 0;
    *result = a / b;
    return 1;
}

int main(void)
{
    double x, y, res;
    char op;
    @@P@@
    printf("Enter expression (num1 operator num2): ");
    if (scanf("%lf %c %lf", &x, &op, &y) != 3) {
        printf("Invalid input.\n");
        return 1;
    }
    switch (op) {
        case '+': printf("Result = %.2f\n", add(x, y)); break;
        case '-': printf("Result = %.2f\n", subtract(x, y)); break;
        case '*': printf("Result = %.2f\n", multiply(x, y)); break;
        case '/':
            if (divide(x, y, &res)) printf("Result = %.2f\n", res);
            else printf("Error: Division by zero is not allowed.\n");
            break;
        default: printf("Invalid operator '%c'.\n", op);
    }
    return 0;
}
'''},
 ["gcc -Wall calculator.c -o calculator", "printf '12 + 8\\n' | ./calculator", "printf '12 - 8\\n' | ./calculator", "printf '12 * 8\\n' | ./calculator",
  "printf '12 / 8\\n' | ./calculator", "printf '12 / 0\\n' | ./calculator", "printf '12 %% 8\\n' | ./calculator"])

# ---------------------------------------------------------------- Q7
add("Q7", "Student Record Management Using Structures (C)",
 "To maintain student records (roll number, name, marks) using structures and functions to accept, calculate and display results.",
 "A college needs to maintain student records containing roll number, name, and marks. Develop a C program using structures and functions to accept, calculate, and display student results.",
 ["Define struct Student {roll, name, marks[3], total, percentage}.", "accept(): read roll, name and three marks.", "calculate(): total = sum of marks; percentage = total / 3.", "display(): print the details and PASS/FAIL (pass if percentage >= 40).", "main(): read n, loop accept + calculate, then display all. Stop."],
 ["A structure groups related data of different types under one name.",
  "Passing a structure pointer to functions avoids copying the whole structure and lets the function modify it."],
 {"student_record.c": r'''
@@C@@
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
    @@P@@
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
'''},
 ["gcc -Wall student_record.c -o student_record", "printf '2\\n101\\nAyush Raj\\n80 75 90\\n102\\nRavi Kumar\\n35 40 28\\n' | ./student_record"])

# ---------------------------------------------------------------- Q8
add("Q8", "Academic Record Processing Using Nested Structures (C)",
 "To manage student records with date of birth using nested structures and to implement display and search functions.",
 "A university application must store student details along with dates of birth. Design a C program using nested structures to manage these records and implement functions to display and search student information.",
 ["Define struct Date {day, month, year}.", "Define struct Student {roll, name, struct Date dob, marks}.", "Initialise an array of students.", "display_all(): loop and print every record (dob accessed as s.dob.day etc.).", "search(): linear search by roll number, return index or -1.", "Read a roll number, call search() and display the record or 'not found'. Stop."],
 ["A nested structure is a structure used as a member of another structure; members are reached with the dot operator repeatedly (s.dob.year).",
  "Linear search compares each record's key with the required key."],
 {"nested.c": r'''
@@C@@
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
    @@P@@
    printf("\nAll student records:\n");
    display_all(list, n);
    printf("\nEnter roll number to search: ");
    if (scanf("%d", &roll) != 1) return 1;
    pos = search(list, n, roll);
    if (pos >= 0) { printf("Record found:\n"); display_student(&list[pos]); }
    else printf("Roll number %d not found.\n", roll);
    return 0;
}
'''},
 ["gcc -Wall nested.c -o nested", "printf '102\\n' | ./nested", "printf '999\\n' | ./nested"])

# ---------------------------------------------------------------- Q9
add("Q9", "Structure Padding and Memory Alignment (C)",
 "To investigate structure padding and memory alignment using different member arrangements and the sizeof() operator.",
 "A developer observes that a structure occupies more memory than the sum of its members' sizes. Write a C program using different member arrangements and sizeof() to investigate structure padding and memory alignment.",
 ["Define several structures with the same members in different orders.", "Print sizeof() of each structure and the sum of its members' sizes.", "Print the offset of each member using offsetof().", "Define one structure with __attribute__((packed)) and compare.", "Explain the differences."],
 ["The compiler inserts padding bytes so that each member starts at an address that is a multiple of its alignment (int = 4, double = 8).",
  "The whole structure size is rounded up to a multiple of its largest member alignment.",
  "Arranging members from largest to smallest reduces padding; the packed attribute removes padding but may slow memory access."],
 {"padding.c": r'''
@@C@@
#include <stdio.h>
#include <stddef.h>

struct A { char c; int i; char d; };            /* poor order   */
struct B { int i; char c; char d; };            /* better order */
struct C { char c; double d; int i; };          /* poor order   */
struct D { double d; int i; char c; };          /* best order   */
struct __attribute__((packed)) E { char c; int i; char d; };   /* no padding */

int main(void)
{
    @@P@@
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
'''},
 ["gcc -Wall padding.c -o padding", "./padding"])

# ---------------------------------------------------------------- Q10
add("Q10", "Employee Salary Modification: Pass by Value vs Pointer (C)",
 "To demonstrate pass-by-value and pointer-based modification of salary values, including swapping two salaries.",
 "An employee management application must update salary values through function calls. Develop a C program demonstrating pass-by-value behavior and pointer-based modification, including swapping two salary values.",
 ["Declare two salaries in main().", "raise_by_value(float s): increases the copy by 10% - original unchanged.", "raise_by_pointer(float *s): increases *s by 10% - original changed.", "swap_salaries(float *a, float *b): swap using a temporary variable.", "Print the values after each call. Stop."],
 ["C passes arguments by value: the function receives a copy, so changes are lost when it returns.",
  "Passing the address (&var) allows the function to modify the caller's variable through the pointer (*ptr)."],
 {"salary.c": r'''
@@C@@
#include <stdio.h>

void raise_by_value(float salary)
{
    salary = salary * 1.10f;
    printf("  Inside raise_by_value  : salary = %.2f\n", salary);
}

void raise_by_pointer(float *salary)
{
    *salary = *salary * 1.10f;
    printf("  Inside raise_by_pointer: salary = %.2f\n", *salary);
}

void swap_salaries(float *a, float *b)
{
    float temp = *a;
    *a = *b;
    *b = temp;
}

int main(void)
{
    float s1 = 30000.0f, s2 = 45000.0f;
    @@P@@
    printf("Initial salaries: s1 = %.2f, s2 = %.2f\n\n", s1, s2);

    printf("Calling raise_by_value(s1):\n");
    raise_by_value(s1);
    printf("  After call, s1 = %.2f  (unchanged)\n\n", s1);

    printf("Calling raise_by_pointer(&s1):\n");
    raise_by_pointer(&s1);
    printf("  After call, s1 = %.2f  (modified)\n\n", s1);

    swap_salaries(&s1, &s2);
    printf("After swap_salaries(&s1, &s2): s1 = %.2f, s2 = %.2f\n", s1, s2);
    return 0;
}
'''},
 ["gcc -Wall salary.c -o salary", "./salary"])

# ---------------------------------------------------------------- Q11
add("Q11", "Sensor Data Processing Using Pointer Arithmetic (C)",
 "To traverse an integer array of sensor readings using pointer arithmetic and compute sum, average, minimum and maximum.",
 "An embedded system collects sensor readings in an integer array. Develop a C program that uses pointer arithmetic to traverse the readings and calculate their sum, average, minimum, and maximum values.",
 ["Declare the readings array and compute n = sizeof(array)/sizeof(array[0]).", "Set pointer p to the first element and end = readings + n.", "While p < end: add *p to sum, update min and max, then p++.", "average = sum / n.", "Print the results. Stop."],
 ["The array name is the address of its first element. p + 1 moves to the next int (4 bytes), because pointer arithmetic is scaled by the element size.",
  "*(p + i) is equivalent to p[i]."],
 {"sensor.c": r'''
@@C@@
#include <stdio.h>

int main(void)
{
    int readings[] = {42, 17, 88, 5, 63, 29, 71, 54, 12, 90};
    int n = sizeof(readings) / sizeof(readings[0]);
    int *p = readings, *end = readings + n;
    int sum = 0, min = *p, max = *p;
    @@P@@
    printf("Readings (via *(readings + i)): ");
    for (int i = 0; i < n; i++) printf("%d ", *(readings + i));
    printf("\n");

    for (; p < end; p++) {
        sum += *p;
        if (*p < min) min = *p;
        if (*p > max) max = *p;
    }
    printf("Sum     = %d\nAverage = %.2f\nMinimum = %d\nMaximum = %d\n",
           sum, (float)sum / n, min, max);
    return 0;
}
'''},
 ["gcc -Wall sensor.c -o sensor", "./sensor"])

# ---------------------------------------------------------------- Q12
add("Q12", "Runtime Data Storage Using malloc() (C)",
 "To allocate memory dynamically with malloc() for an unknown number of readings, process them, check allocation failure and free the memory.",
 "A monitoring application cannot determine the number of readings before execution. Develop a C program using malloc() to allocate memory dynamically, process the readings, check allocation failures, and release memory appropriately.",
 ["Read the number of readings n at run time (n > 0).", "ptr = malloc(n * sizeof(int)).", "If ptr == NULL print an error and exit.", "Read n readings into the allocated block.", "Compute sum, average, minimum and maximum.", "free(ptr); ptr = NULL. Stop."],
 ["malloc() reserves memory on the heap at run time and returns its address, or NULL on failure.",
  "Every successful allocation must be released with free() to avoid memory leaks; setting the pointer to NULL avoids dangling pointers."],
 {"dynamic_readings.c": r'''
@@C@@
#include <stdio.h>
#include <stdlib.h>

int main(void)
{
    int n, *ptr, sum = 0, min, max;
    @@P@@
    printf("How many readings? ");
    if (scanf("%d", &n) != 1 || n <= 0) { printf("Invalid number of readings.\n"); return 1; }

    ptr = (int *)malloc(n * sizeof(int));
    if (ptr == NULL) { printf("Memory allocation failed!\n"); return 1; }

    printf("Enter %d readings: ", n);
    for (int i = 0; i < n; i++) scanf("%d", &ptr[i]);

    min = max = ptr[0];
    for (int i = 0; i < n; i++) {
        sum += ptr[i];
        if (ptr[i] < min) min = ptr[i];
        if (ptr[i] > max) max = ptr[i];
    }
    printf("Sum = %d, Average = %.2f, Min = %d, Max = %d\n", sum, (float)sum / n, min, max);

    free(ptr);
    ptr = NULL;
    printf("Memory released successfully.\n");
    return 0;
}
'''},
 ["gcc -Wall dynamic_readings.c -o dynamic_readings", "printf '5\\n12 45 7 33 21\\n' | ./dynamic_readings", "printf '0\\n' | ./dynamic_readings"])

# ---------------------------------------------------------------- Q13
add("Q13", "Comparing malloc() and calloc() (C)",
 "To compare the initialization behaviour of malloc() and calloc() and to deallocate memory properly.",
 "A developer must choose an allocation method for storing records. Create a C program demonstrating malloc() and calloc(), compare their initialization behavior, and ensure proper deallocation.",
 ["Allocate and free a block filled with 99 so that old data remains in the heap (demonstration only).", "Allocate 5 integers using malloc() and print them.", "Allocate 5 integers using calloc() and print them.", "Compare: malloc contents are indeterminate, calloc contents are all zero.", "free() both blocks and set pointers to NULL."],
 ["malloc(size) does not initialise memory - it may contain garbage left from earlier use. calloc(count, size) initialises every byte to zero.",
  "Reading uninitialised malloc memory is undefined behaviour; it is done here only to demonstrate the difference.",
  "Both must be released with free()."],
 {"malloc_calloc.c": r'''
@@C@@
#include <stdio.h>
#include <stdlib.h>
#define N 5

int main(void)
{
    int i;
    @@P@@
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
'''},
 ["gcc malloc_calloc.c -o malloc_calloc", "./malloc_calloc"])

# ---------------------------------------------------------------- Q14
add("Q14", "Expanding Data Capacity Using realloc() (C)",
 "To resize a dynamically allocated array of records with realloc() while preserving existing data and handling allocation failure safely.",
 "A student registration application initially allocates space for a limited number of records. Implement dynamic resizing using realloc() when additional records are entered, preserving existing data and safely handling allocation failures.",
 ["Allocate space for capacity = 2 records using malloc().", "Repeatedly read roll number and name (roll 0 stops).", "If count == capacity: tmp = realloc(recs, 2*capacity*sizeof(record)).", "If tmp == NULL keep the old block and stop; otherwise recs = tmp and update capacity.", "Store the record, count++.", "Display all records and free(recs). Stop."],
 ["realloc() resizes a block and copies the old contents to the new location if needed.",
  "Always assign the result to a temporary pointer first: if realloc fails it returns NULL and the original block is still valid (assigning directly would leak it)."],
 {"resize.c": r'''
@@C@@
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

struct Record { int roll; char name[30]; };

int main(void)
{
    int capacity = 2, count = 0;
    struct Record *recs = malloc(capacity * sizeof *recs);
    @@P@@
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
'''},
 ["gcc -Wall resize.c -o resize", "printf '1 Ayush\\n2 Rahul\\n3 Priya\\n4 Neha\\n5 Kiran\\n0\\n' | ./resize"])

# ---------------------------------------------------------------- Q15
add("Q15", "Dynamic Student Database (C)",
 "To develop a student database using a dynamically allocated array of structures that grows at runtime, with insert, search and display operations.",
 "A college requires a student database whose capacity can grow at runtime. Develop a C application using a dynamically allocated array of structures to insert, search, and display records while managing memory safely.",
 ["Allocate an array of structures with initial capacity 2.", "Show a menu: 1 Insert, 2 Search, 3 Display, 4 Exit.", "Insert: if size == capacity, realloc to double the capacity; then store the record.", "Search: linear search by roll number.", "Display: print all records.", "On exit free() the array. Stop."],
 ["A dynamic array of structures combines malloc/realloc with structure access using the arrow operator (->).",
  "Memory safety: check every allocation, use a temporary pointer with realloc, free before exit."],
 {"studentdb.c": r'''
@@C@@
#include <stdio.h>
#include <stdlib.h>

typedef struct { int roll; char name[30]; float marks; } Student;

int main(void)
{
    int capacity = 2, size = 0, choice, roll;
    Student *db = malloc(capacity * sizeof(Student));
    @@P@@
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
'''},
 ["gcc -Wall studentdb.c -o studentdb",
  "printf '1\\n101 Ayush 88.5\\n1\\n102 Ravi 76\\n1\\n103 Mina 91\\n3\\n2\\n102\\n2\\n999\\n4\\n' | ./studentdb"])

# ---------------------------------------------------------------- Q16
add("Q16", "Function Execution and Stack Frames (C)",
 "To demonstrate parameter passing in int square(int x) and to illustrate the function call with a labelled stack-frame diagram.",
 "Write a C program using the user-defined function int square(int x). Demonstrate parameter passing and illustrate the function call using a labelled stack-frame diagram.",
 ["main() declares num = 5 and calls square(num).", "A new stack frame is pushed: argument x (copy of num), return address, saved frame pointer, local variable result.", "square() computes result = x * x and returns it in a register.", "The frame is popped; control returns to main(), which stores the value in res.", "Print the result and the addresses of the variables. Stop."],
 ["Each function call creates a stack frame holding its arguments, return address, saved base pointer and local variables. The stack grows toward lower addresses on x86-64.",
  "x inside square() is a copy of num, so it has a different address.",
  "Stack-frame diagram (draw this neatly in your record):"
  "\n\n High address\n +---------------------------+\n |  main() frame             |\n |    num = 5               |\n |    res = (to be set)     |\n +---------------------------+\n |  return address (-> main) |  <- pushed by CALL\n |  saved EBP/RBP (main)     |  <- saved frame pointer\n +---------------------------+\n |  square() frame           |\n |    x = 5 (copy of num)   |\n |    result = 25           |\n +---------------------------+  <- stack pointer (RSP)\n Low address"],
 {"square.c": r'''
@@C@@
#include <stdio.h>

int square(int x)
{
    int result = x * x;
    printf("Inside square(): x = %d  (address of x      = %p)\n", x, (void *)&x);
    printf("Inside square(): result = %d (address of result = %p)\n", result, (void *)&result);
    return result;
}

int main(void)
{
    int num = 5, res;
    @@P@@
    printf("In main(): num = %d (address of num = %p)\n", num, (void *)&num);
    res = square(num);
    printf("In main(): square(%d) = %d\n", num, res);
    return 0;
}
'''},
 ["gcc -Wall square.c -o square", "./square"])

# ---------------------------------------------------------------- Q17
add("Q17", "Debugging with GDB",
 "To use GDB to set a breakpoint in add(), step into the function, inspect parameter values and continue execution.",
 "Write a C program containing main() and add() functions. Use GDB to set a breakpoint in add(), step into the function, inspect parameter values, and continue execution.",
 ["Write the program with main() and add().", "Compile with debugging information: gcc -g -O0.", "Start GDB: gdb ./gdbdemo.", "break add -> run -> info args -> step -> info locals -> print sum -> bt -> continue.", "Observe the values and the program output. Quit GDB."],
 ["-g stores line-number and variable information so GDB can show source code; -O0 disables optimisation so code runs in source order.",
  "Key commands: break (set breakpoint), run, step (enter function), next (step over), print, info args/locals, bt (backtrace), continue, quit.",
  "For your screenshot, also run interactively:  gdb ./gdbdemo   then type: break add, run, info args, step, info locals, continue, quit."],
 {"gdbdemo.c": r'''
@@C@@
#include <stdio.h>

int add(int a, int b)
{
    int sum = a + b;
    return sum;
}

int main(void)
{
    int x = 10, y = 20, result;
    @@P@@
    result = add(x, y);
    printf("Sum = %d\n", result);
    return 0;
}
'''},
 ["gcc -g -O0 gdbdemo.c -o gdbdemo",
  "gdb -q -batch -ex 'break add' -ex 'run' -ex 'info args' -ex 'step' -ex 'info locals' -ex 'print sum' -ex 'bt' -ex 'continue' ./gdbdemo 2>&1"])

# ---------------------------------------------------------------- Q18
add("Q18", "Automated Application Building with a Makefile",
 "To create a Makefile that builds a program from main.c, math.c and math.h using CC and CFLAGS macros, dependencies and a clean rule.",
 "A development team maintains a C application across multiple source files. Create a Makefile to build a program using main.c, math.c, and math.h, including the CC and CFLAGS macros, dependencies, and a clean rule.",
 ["Write math.h (declarations) and math.c (definitions).", "Write main.c that includes \"math.h\" and calls the functions.", "Define macros CC = gcc and CFLAGS = -Wall -Wextra -g.", "Write rules: target: dependencies <TAB> command.", "Add 'clean' to remove object files and executable.", "Run make, run the program, run make again (nothing to do), then make clean."],
 ["make rebuilds only the files whose dependencies changed (it compares time stamps).",
  "Rule format:  target: prerequisites  followed by a command line that MUST start with a TAB character.",
  "$(CC) and $(CFLAGS) are macros; clean is a phony target with no prerequisites."],
 {"math.h": r'''
@@C@@
#ifndef MATH_H
#define MATH_H
int add(int a, int b);
int multiply(int a, int b);
long factorial(int n);
#endif
''',
  "math.c": r'''
@@C@@
#include "math.h"

int add(int a, int b)      { return a + b; }
int multiply(int a, int b) { return a * b; }
long factorial(int n)
{
    long f = 1;
    for (int i = 2; i <= n; i++) f *= i;
    return f;
}
''',
  "main.c": r'''
@@C@@
#include <stdio.h>
#include "math.h"

int main(void)
{
    @@P@@
    printf("add(12, 8)      = %d\n", add(12, 8));
    printf("multiply(6, 7)  = %d\n", multiply(6, 7));
    printf("factorial(5)    = %ld\n", factorial(5));
    return 0;
}
''',
  "Makefile": r'''
@@B@@
CC     = gcc
CFLAGS = -Wall -Wextra -g
TARGET = calc_app
OBJS   = main.o math.o

all: $(TARGET)

$(TARGET): $(OBJS)
@@T@@$(CC) $(CFLAGS) -o $(TARGET) $(OBJS)
@@T@@@echo "Build finished by Ayush Raj (24E118A41)"

main.o: main.c math.h
@@T@@$(CC) $(CFLAGS) -c main.c

math.o: math.c math.h
@@T@@$(CC) $(CFLAGS) -c math.c

clean:
@@T@@rm -f $(OBJS) $(TARGET)
'''},
 ["make", "./calc_app", "make", "make clean", "ls"])

# ---------------------------------------------------------------- Q19
add("Q19", "Reusable Mathematical Utilities: Static Library",
 "To create a static library of utility functions, link it to a separate program and run the program.",
 "A software company wants to reuse mathematical functions across multiple C applications. Develop a static library containing utility functions, link it to a separate program, and demonstrate successful execution.",
 ["Write mathutils.h and mathutils.c (square, cube, gcd, factorial).", "Compile to an object file: gcc -c mathutils.c.", "Create the archive: ar rcs libmathutils.a mathutils.o.", "Write app.c that includes mathutils.h.", "Link: gcc app.c -L. -lmathutils -o app_static.", "Run ./app_static. Stop."],
 ["A static library (.a) is an archive of object files. The linker copies the needed code into the executable at link time, so the program runs without the library afterwards.",
  "-L. tells gcc where to search for libraries; -lmathutils means libmathutils.a."],
 {"mathutils.h": r'''
@@C@@
#ifndef MATHUTILS_H
#define MATHUTILS_H
int  square(int n);
int  cube(int n);
int  gcd(int a, int b);
long factorial(int n);
#endif
''',
  "mathutils.c": r'''
@@C@@
#include "mathutils.h"

int square(int n) { return n * n; }
int cube(int n)   { return n * n * n; }
int gcd(int a, int b)
{
    while (b != 0) { int t = b; b = a % b; a = t; }
    return a;
}
long factorial(int n)
{
    long f = 1;
    for (int i = 2; i <= n; i++) f *= i;
    return f;
}
''',
  "app.c": r'''
@@C@@
#include <stdio.h>
#include "mathutils.h"

int main(void)
{
    @@P@@
    printf("square(9)      = %d\n", square(9));
    printf("cube(4)        = %d\n", cube(4));
    printf("gcd(48, 18)    = %d\n", gcd(48, 18));
    printf("factorial(6)   = %ld\n", factorial(6));
    return 0;
}
'''},
 ["gcc -Wall -c mathutils.c -o mathutils.o", "ar rcs libmathutils.a mathutils.o", "ar -t libmathutils.a", "gcc -Wall app.c -L. -lmathutils -o app_static",
  "./app_static", "ls -l libmathutils.a app_static"])

# ---------------------------------------------------------------- Q20
add("Q20", "Shared Utility Library and Runtime Library Path",
 "To create a shared library, link it to an application and configure the runtime library search path.",
 "A development team needs multiple applications to use common functions. Create a shared C library, link it to an application, and configure the runtime library search path as required.",
 ["Write sharedutils.h / sharedutils.c (is_prime, max_of, reverse_string).", "Compile position-independent code: gcc -fPIC -c.", "Create the shared object: gcc -shared -o libsharedutils.so.", "Link an application with -L. -lsharedutils and try to run it (fails: library not found).", "Fix 1: LD_LIBRARY_PATH=. ./app_noRpath.", "Fix 2: link with -Wl,-rpath,'$ORIGIN' so the path is stored inside the executable.", "Check with ldd and run. Stop."],
 ["A shared library (.so) is loaded at run time and shared by many programs, so executables stay small and the library can be updated independently.",
  "The dynamic loader searches LD_LIBRARY_PATH, the rpath embedded in the executable, and system directories such as /usr/lib. If it cannot find the library: 'error while loading shared libraries'.",
  "-fPIC makes code position independent, which shared libraries require."],
 {"sharedutils.h": r'''
@@C@@
#ifndef SHAREDUTILS_H
#define SHAREDUTILS_H
int  is_prime(int n);
int  max_of(int a, int b);
void reverse_string(char *s);
#endif
''',
  "sharedutils.c": r'''
@@C@@
#include <string.h>
#include "sharedutils.h"

int is_prime(int n)
{
    if (n < 2) return 0;
    for (int i = 2; i * i <= n; i++)
        if (n % i == 0) return 0;
    return 1;
}
int max_of(int a, int b) { return a > b ? a : b; }
void reverse_string(char *s)
{
    int i = 0, j = (int)strlen(s) - 1;
    while (i < j) { char t = s[i]; s[i++] = s[j]; s[j--] = t; }
}
''',
  "app.c": r'''
@@C@@
#include <stdio.h>
#include <string.h>
#include "sharedutils.h"

int main(void)
{
    char word[] = "AyushRaj";
    @@P@@
    printf("is_prime(29)   = %d\n", is_prime(29));
    printf("max_of(14, 52) = %d\n", max_of(14, 52));
    reverse_string(word);
    printf("reversed name  = %s\n", word);
    return 0;
}
'''},
 ["gcc -Wall -fPIC -c sharedutils.c -o sharedutils.o", "gcc -shared -o libsharedutils.so sharedutils.o",
  "gcc -Wall app.c -L. -lsharedutils -o app_noRpath", "./app_noRpath", "ldd app_noRpath | grep sharedutils",
  "LD_LIBRARY_PATH=. ./app_noRpath", "gcc -Wall app.c -L. -lsharedutils -Wl,-rpath,'$ORIGIN' -o app_rpath",
  "ldd app_rpath | grep sharedutils", "./app_rpath"])

# ---------------------------------------------------------------- Q21
add("Q21", "Debugging with GDB and Low-Level Integration with Assembly",
 "To use GDB to find and correct a logic error in a C program and to integrate an Assembly-language function with C.",
 "An application produces incorrect results, and a performance-critical operation must be implemented in Assembly. Use GDB to identify and correct a program error, then integrate an Assembly-language function with C and verify the output.",
 ["Write buggy.c that computes an average using integer division (output 26.00 instead of 26.25).", "Compile with -g and run it to see the wrong result.", "Use GDB: break average, run, info args, print total / count, print (float)total / count to locate the error.", "Fix: cast one operand to float -> (float)total / count.", "Write fastadd.s containing fast_add(int, int) (System V x86-64: arguments in EDI, ESI; result in EAX).", "Call fast_add() from fixed.c, build with gcc fixed.c fastadd.s and verify the output 26.25."],
 ["Bug found with GDB: total / count is evaluated with both operands int, so the fractional part (.25) is lost before it is stored in the float.",
  "In the x86-64 System V calling convention the first two integer arguments are passed in the EDI and ESI registers and the return value is in EAX.",
  "Assembly files (.s) are assembled by gcc and linked with the C object file; the function is made visible with .globl."],
 {"buggy.c": r'''
@@C@@
#include <stdio.h>

float average(int total, int count)
{
    float avg = total / count;          /* BUG: integer division */
    return avg;
}

int main(void)
{
    int data[4] = {10, 20, 30, 45}, total = 0;
    @@P@@
    for (int i = 0; i < 4; i++) total += data[i];
    printf("Total   = %d\n", total);
    printf("Average = %.2f   (expected 26.25)\n", average(total, 4));
    return 0;
}
''',
  "fastadd.s": r'''
@@B@@
    .text
    .globl fast_add
    .type  fast_add, @function
fast_add:
    movl    %edi, %eax        # eax = first argument
    addl    %esi, %eax        # eax = eax + second argument
    ret                       # result is returned in eax
    .section .note.GNU-stack,"",@progbits
''',
  "fixed.c": r'''
@@C@@
#include <stdio.h>

extern int fast_add(int a, int b);      /* implemented in fastadd.s */

float average(int total, int count)
{
    float avg = (float)total / count;   /* FIX: cast to float */
    return avg;
}

int main(void)
{
    int data[4] = {10, 20, 30, 45}, total = 0;
    @@P@@
    for (int i = 0; i < 4; i++) total = fast_add(total, data[i]);
    printf("Total   = %d\n", total);
    printf("Average = %.2f   (expected 26.25)\n", average(total, 4));
    return 0;
}
'''},
 ["gcc -g -O0 buggy.c -o buggy", "./buggy",
  "gdb -q -batch -ex 'break average' -ex 'run' -ex 'info args' -ex 'print total / count' -ex 'print (float)total / count' -ex 'next' -ex 'print avg' ./buggy 2>&1",
  "gcc -Wall -g fixed.c fastadd.s -o fixed", "./fixed"])

# ---------------------------------------------------------------- Q22
add("Q22", "C and Assembly Integration",
 "To write an external Assembly function add_asm() in add.s, call it from a C program, and verify the result.",
 "Write an external Assembly-language function add_asm() in add.s to add two integers and call it from a C program. Compile, link, and execute the application, and verify the result.",
 ["Write add.s with a global label add_asm: copy first argument (EDI) to EAX, add second argument (ESI), return.", "Write main.c declaring extern int add_asm(int, int).", "Call add_asm(25, 17) and also compute 25 + 17 in C.", "Compare both results and print the verification.", "Compile and link: gcc main.c add.s -o addprog. Run ./addprog."],
 ["The assembler converts add.s to an object file; the linker resolves the symbol add_asm used in main.c.",
  "Arguments: EDI (a), ESI (b); return value: EAX (System V AMD64 ABI). This requires a 64-bit x86 Ubuntu VM."],
 {"add.s": r'''
@@B@@
    .text
    .globl add_asm
    .type  add_asm, @function
add_asm:
    movl    %edi, %eax        # eax = a
    addl    %esi, %eax        # eax = a + b
    ret
    .section .note.GNU-stack,"",@progbits
''',
  "main.c": r'''
@@C@@
#include <stdio.h>

extern int add_asm(int a, int b);

int main(void)
{
    int a = 25, b = 17;
    int r_asm = add_asm(a, b), r_c = a + b;
    @@P@@
    printf("add_asm(%d, %d) = %d\n", a, b, r_asm);
    printf("C  result       = %d\n", r_c);
    printf("Verification    : %s\n", r_asm == r_c ? "PASSED (results match)" : "FAILED");
    return 0;
}
'''},
 ["gcc -c add.s -o add.o", "objdump -d add.o", "gcc -Wall main.c add.o -o addprog", "./addprog"])

# ---------------------------------------------------------------- Q23
add("Q23", "Integrated Student Information System (Modular C + Makefile + Bash + GDB)",
 "To develop a modular Student Information System using structures, pointers and dynamic memory, integrated with a Makefile, Bash test automation, debugging and testing.",
 "A college requires a student information system supporting record management and automated reporting. Develop a modular C application using structures, pointers, and dynamic memory allocation, integrating a Makefile, Bash automation, debugging, and testing.",
 ["Design modules: student.h (interface), student.c (database functions), main.c (menu).", "Database = dynamic array of Student structures with size and capacity; grows with realloc().", "Functions: db_init, db_add (validation + duplicate check), db_search, db_display, db_report, db_free.", "Makefile: targets all, test, debug (GDB), clean.", "run_tests.sh: builds the project, feeds test input, checks the output with grep and prints PASS/FAIL, shows report.txt.", "Debug with GDB (make debug) and finish with make clean."],
 ["Modular design: the header file declares the interface, student.c hides the implementation and main.c only uses the interface.",
  "Memory management: malloc in db_init, realloc (via temporary pointer) in db_add, free in db_free; no leaks.",
  "Testing: automated Bash script checks valid insert, duplicate rejection, search and report generation.",
  "Debugging: 'make debug' runs the program under GDB with a breakpoint at db_add and prints the backtrace and arguments."],
 {"student.h": r'''
@@C@@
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
''',
  "student.c": r'''
@@C@@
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
''',
  "main.c": r'''
@@C@@
#include <stdio.h>
#include "student.h"

int main(void)
{
    Database db;
    int choice, roll;
    char name[40];
    float marks;
    @@P@@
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
''',
  "test_input.txt": r'''
1
101 Ayush 88.5
1
102 Ravi 72
1
103 Mina 91
1
101 Duplicate 50
2
102
3
4
5
''',
  "Makefile": r'''
@@B@@
CC     = gcc
CFLAGS = -Wall -Wextra -g
OBJS   = main.o student.o

all: sis

sis: $(OBJS)
@@T@@$(CC) $(CFLAGS) -o sis $(OBJS)

main.o: main.c student.h
@@T@@$(CC) $(CFLAGS) -c main.c

student.o: student.c student.h
@@T@@$(CC) $(CFLAGS) -c student.c

test: sis
@@T@@bash run_tests.sh

debug: sis
@@T@@gdb -q -batch -ex "break db_add" -ex "run < test_input.txt" -ex "bt" -ex "info args" -ex "continue" ./sis

clean:
@@T@@rm -f $(OBJS) sis report.txt test_output.txt
''',
  "run_tests.sh": r'''
#!/bin/bash
@@B@@
@@E@@
PASS=0; FAIL=0
make clean > /dev/null && make || { echo "BUILD FAILED"; exit 1; }

./sis < test_input.txt > test_output.txt

check() {   # $1 = text to look for, $2 = description
    if grep -q "$1" test_output.txt; then echo "PASS: $2"; PASS=$((PASS+1))
    else echo "FAIL: $2"; FAIL=$((FAIL+1)); fi
}
check "Record added"        "records inserted"
check "Capacity increased"  "database grew automatically (realloc)"
check "Duplicate roll"      "duplicate roll number rejected"
check "Record found"        "search finds existing record"
check "Report written"      "report generated"
if [ -s report.txt ]; then echo "PASS: report.txt created"; PASS=$((PASS+1)); else echo "FAIL: report.txt missing"; FAIL=$((FAIL+1)); fi

echo "-----------------------------------"
echo "Tests passed: $PASS   Tests failed: $FAIL"
echo "---------- report.txt ----------"
cat report.txt
[ $FAIL -eq 0 ]
'''},
 ["chmod +x run_tests.sh", "bash -n run_tests.sh && echo 'Syntax OK'", "make", "./run_tests.sh", "make debug 2>&1 | head -30", "make clean", "ls"])

# =====================================================================
#                       RUN EVERYTHING
# =====================================================================
if platform.machine() not in ("x86_64", "AMD64"):
    print("WARNING: this machine is %s - the Assembly programs (Q21, Q22) need 64-bit x86." % platform.machine())

def run_all():
    for e in EXPS:
        d = os.path.join(BASE, "%s_%s" % (e["id"], "".join(ch if ch.isalnum() else "_" for ch in e["title"].split("(")[0].split(":")[0].strip())[:30].strip("_")))
        e["dir"] = d
        if os.path.isdir(d):
            shutil.rmtree(d)
        os.makedirs(d)
        for fn, code in e["files"].items():
            with open(os.path.join(d, fn), "w") as f:
                f.write(code)
            if fn.endswith(".sh"):
                os.chmod(os.path.join(d, fn), 0o755)
        out = []
        for c in e["cmds"]:
            r = subprocess.run(c, shell=True, cwd=d, executable="/bin/bash", stdin=subprocess.DEVNULL,
                               stdout=subprocess.PIPE, stderr=subprocess.STDOUT, universal_newlines=True, timeout=120)
            out.append("$ " + c + ("\n" + r.stdout.rstrip("\n") if r.stdout.strip() else ""))
        text = "\n\n".join(out)
        lines = text.split("\n")
        if len(lines) > 90:
            lines = lines[:90] + ["... (output truncated in report; see output.txt for full text)"]
        e["output"] = "\n".join(lines)
        with open(os.path.join(d, "output.txt"), "w") as f:
            f.write(text + "\n")
        # helper scripts that make screenshots easy
        files = " ".join(shlex.quote(x) for x in e["files"])
        with open(os.path.join(d, "show_code.sh"), "w") as f:
            f.write("#!/bin/bash\ncd \"$(dirname \"$0\")\"\nclear\nfor f in %s; do echo \"===== $f =====\"; cat -n \"$f\"; echo; done\n" % files)
        with open(os.path.join(d, "show_output.sh"), "w") as f:
            f.write("#!/bin/bash\ncd \"$(dirname \"$0\")\"\nclear\necho \"Name: %s | Reg No: %s\"\n" % (NAME, REG))
            for c in e["cmds"]:
                f.write("echo %s\n%s\n" % (shlex.quote("$ " + c), c))
        print("  done: %s" % os.path.basename(d))

# ----------------------------- Word report -----------------------------
def shade(cell, color):
    tcPr = cell._tc.get_or_add_tcPr()
    shd = OxmlElement("w:shd")
    shd.set(qn("w:val"), "clear"); shd.set(qn("w:color"), "auto"); shd.set(qn("w:fill"), color)
    tcPr.append(shd)

def no_split(row):
    trPr = row._tr.get_or_add_trPr()
    el = OxmlElement("w:cantSplit"); trPr.append(el)

def setfont(run, name, size=None, bold=None, italic=None, color=None):
    run.font.name = name
    run._element.get_or_add_rPr().rFonts.set(qn("w:eastAsia"), name)
    if size: run.font.size = Pt(size)
    if bold is not None: run.bold = bold
    if italic is not None: run.italic = italic
    if color: run.font.color.rgb = RGBColor(*color)

def para(doc, text="", bold=False, size=12, align=None, italic=False, space_after=6, font="Times New Roman"):
    p = doc.add_paragraph()
    r = p.add_run(text)
    setfont(r, font, size, bold, italic)
    p.paragraph_format.space_after = Pt(space_after)
    if align: p.alignment = align
    return p

def sec(doc, label):
    p = doc.add_paragraph()
    r = p.add_run(label)
    setfont(r, "Times New Roman", 13, True)
    p.paragraph_format.space_before = Pt(10)
    p.paragraph_format.space_after = Pt(4)
    p.paragraph_format.keep_with_next = True

def code_box(doc, text, size=8.5, fill="F2F2F2", title=None):
    if title:
        p = doc.add_paragraph()
        r = p.add_run(title); setfont(r, "Times New Roman", 11, True, True)
        p.paragraph_format.space_after = Pt(2); p.paragraph_format.keep_with_next = True
    t = doc.add_table(rows=1, cols=1)
    t.style = "Table Grid"
    c = t.rows[0].cells[0]
    shade(c, fill)
    first = True
    for line in text.rstrip("\n").split("\n"):
        p = c.paragraphs[0] if first else c.add_paragraph()
        first = False
        p.paragraph_format.space_after = Pt(0); p.paragraph_format.space_before = Pt(0)
        r = p.add_run(line if line else " ")
        setfont(r, "Courier New", size)
    doc.add_paragraph().paragraph_format.space_after = Pt(2)

def blank_box(doc, label, height):
    t = doc.add_table(rows=1, cols=1)
    t.style = "Table Grid"
    row = t.rows[0]
    row.height = Inches(height); row.height_rule = WD_ROW_HEIGHT_RULE.AT_LEAST
    no_split(row)
    p = row.cells[0].paragraphs[0]
    r = p.add_run(label)
    setfont(r, "Times New Roman", 9, False, True, (0x80, 0x80, 0x80))
    doc.add_paragraph().paragraph_format.space_after = Pt(2)

def page_number(par):
    r = par.add_run()
    for kind, txt in (("begin", None), (None, " PAGE "), ("end", None)):
        if kind:
            el = OxmlElement("w:fldChar"); el.set(qn("w:fldCharType"), kind)
        else:
            el = OxmlElement("w:instrText"); el.set(qn("xml:space"), "preserve"); el.text = txt
        r._r.append(el)
    setfont(r, "Times New Roman", 10)

def build_doc():
    doc = Document()
    s = doc.sections[0]
    s.page_width, s.page_height = Inches(8.27), Inches(11.69)
    s.left_margin = s.right_margin = Inches(0.9)
    s.top_margin = s.bottom_margin = Inches(0.9)
    hp = s.header.paragraphs[0]
    hr = hp.add_run("%s | %s | Systems Programming in UNIX/Linux - Lab Assignment 2" % (NAME, REG))
    setfont(hr, "Times New Roman", 9, italic=True)
    fp = s.footer.paragraphs[0]; fp.alignment = WD_ALIGN_PARAGRAPH.CENTER
    page_number(fp)

    # cover page
    for _ in range(5): para(doc, "")
    para(doc, "SYSTEMS PROGRAMMING IN UNIX/LINUX", True, 24, WD_ALIGN_PARAGRAPH.CENTER, space_after=10)
    para(doc, "LAB ASSIGNMENT - 2", True, 20, WD_ALIGN_PARAGRAPH.CENTER, space_after=40)
    para(doc, "Name : %s" % NAME, True, 16, WD_ALIGN_PARAGRAPH.CENTER, space_after=6)
    para(doc, "Registration No. : %s" % REG, True, 16, WD_ALIGN_PARAGRAPH.CENTER, space_after=30)
    para(doc, "Platform: Ubuntu Linux (VirtualBox)  |  Compiler: GCC  |  Shell: Bash", False, 12, WD_ALIGN_PARAGRAPH.CENTER, space_after=6)
    para(doc, "Submitted to: ______________________________", False, 12, WD_ALIGN_PARAGRAPH.CENTER, space_after=6)
    para(doc, "Date: ______________________________", False, 12, WD_ALIGN_PARAGRAPH.CENTER)
    doc.add_page_break()

    # index
    para(doc, "INDEX", True, 16, WD_ALIGN_PARAGRAPH.CENTER, space_after=10)
    tbl = doc.add_table(rows=1, cols=3); tbl.style = "Table Grid"
    for i, h in enumerate(("S.No.", "Experiment", "Title")):
        c = tbl.rows[0].cells[i]; c.text = ""
        setfont(c.paragraphs[0].add_run(h), "Times New Roman", 11, True); shade(c, "D9D9D9")
    for n, e in enumerate(EXPS, 1):
        cells = tbl.add_row().cells
        label = {"E": "Experiment " + e["id"][1:]}.get(e["id"][0], "Question " + e["id"][1:])
        for c, t in zip(cells, (str(n), label, e["title"])):
            setfont(c.paragraphs[0].add_run(t), "Times New Roman", 11)
    for row in tbl.rows:
        row.cells[0].width = Inches(0.6); row.cells[1].width = Inches(1.4); row.cells[2].width = Inches(4.3)
    doc.add_page_break()

    for e in EXPS:
        label = ("Experiment " + e["id"][1:]) if e["id"][0] == "E" else ("Question " + e["id"][1:])
        h = doc.add_paragraph()
        r = h.add_run("%s: %s" % (label, e["title"]))
        setfont(r, "Times New Roman", 15, True)
        h.paragraph_format.keep_with_next = True
        hp = h._p.get_or_add_pPr(); b = OxmlElement("w:pBdr"); bt = OxmlElement("w:bottom")
        for k, v in (("val", "single"), ("sz", "8"), ("space", "1"), ("color", "000000")): bt.set(qn("w:" + k), v)
        b.append(bt); hp.append(b)

        sec(doc, "Aim");               para(doc, e["aim"])
        sec(doc, "Problem Statement"); para(doc, e["problem"])
        sec(doc, "Algorithm")
        for i, step in enumerate(e["algo"], 1):
            para(doc, "%d.  %s" % (i, step), space_after=2)
        sec(doc, "Concepts / Explanation")
        for x in e["explain"]:
            if "\n" in x:
                head, _, diagram = x.partition("\n")
                para(doc, head, space_after=2)
                code_box(doc, diagram.strip("\n"), 9, "FFFFFF")
            else:
                para(doc, "-  " + x, space_after=2)
        sec(doc, "Source Code")
        for fn, code in e["files"].items():
            code_box(doc, code, 8.5, title="File: " + fn)
        sec(doc, "Compilation / Execution Commands")
        code_box(doc, "\n".join("$ " + c for c in e["cmds"]), 9, "FFFFFF")
        sec(doc, "Sample Output (text captured from the terminal)")
        code_box(doc, e["output"], 8.5, "FFFFFF")
        sec(doc, "Screenshot of Source Code")
        blank_box(doc, "[ Paste screenshot of the source code here - must show Name: %s | Reg No: %s ]" % (NAME, REG), 3.6)
        sec(doc, "Screenshot of Output")
        blank_box(doc, "[ Paste screenshot of the terminal output here ]", 3.6)
        sec(doc, "Result")
        para(doc, "The program/script was written, compiled (where applicable) and executed successfully, and the output was verified.")
        doc.add_page_break()

    # final note
    para(doc, "CONCLUSION", True, 15, WD_ALIGN_PARAGRAPH.CENTER, space_after=8)
    para(doc, "In this assignment C programs, Bash scripts, Makefiles, static and shared libraries and Assembly-language functions were developed on Ubuntu Linux using GCC and GDB. Dynamic memory management, debugging and modular program design were practised and tested.")
    out = os.path.join(BASE, "%s_%s_Lab2_Report.docx" % (NAME.replace(" ", "_"), REG))
    doc.save(out)
    return out

print("  Creating files, compiling and running every program ...")
run_all()
print("  Building the Word report ...")
docx_path = build_doc()
zip_base = os.path.join(BASE, "%s_%s_Lab2_Submission" % (NAME.replace(" ", "_"), REG))
shutil.make_archive(zip_base, "zip", BASE)
print("\n  REPORT : %s" % docx_path)
print("  ZIP    : %s.zip" % zip_base)
