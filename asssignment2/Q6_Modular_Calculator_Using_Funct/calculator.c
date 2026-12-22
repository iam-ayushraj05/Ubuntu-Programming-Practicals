/* Name: Ayush Raj | Registration No: 24E118A41 */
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
    printf("Name: Ayush Raj | Reg No: 24E118A41\n");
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
