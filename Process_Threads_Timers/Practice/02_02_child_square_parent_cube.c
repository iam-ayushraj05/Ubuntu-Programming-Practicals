#include <stdio.h>
#include <unistd.h>
#include <sys/wait.h>

int main(void)
{
    int number;
    printf("Enter a number: ");
    scanf("%d", &number);

    pid_t pid = fork();

    if (pid < 0) {
        perror("fork");
        return 1;
    }

    if (pid == 0) {
        printf("Child: square = %d\n", number * number);
    } else {
        printf("Parent: cube = %d\n", number * number * number);
        wait(NULL);
    }

    return 0;
}
