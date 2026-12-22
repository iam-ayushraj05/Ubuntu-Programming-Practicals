#include <stdio.h>
#include <unistd.h>
#include <sys/wait.h>

int main(void)
{
    pid_t first = fork();

    if (first < 0) {
        perror("first fork");
        return 1;
    }

    if (first == 0) {
        printf("First child: PID=%d PPID=%d\n", getpid(), getppid());
        return 0;
    }

    pid_t second = fork();

    if (second < 0) {
        perror("second fork");
        wait(NULL);
        return 1;
    }

    if (second == 0) {
        printf("Second child: PID=%d PPID=%d\n", getpid(), getppid());
        return 0;
    }

    printf("Parent: PID=%d, child PIDs=%d and %d\n", getpid(), first, second);
    wait(NULL);
    wait(NULL);
    return 0;
}
