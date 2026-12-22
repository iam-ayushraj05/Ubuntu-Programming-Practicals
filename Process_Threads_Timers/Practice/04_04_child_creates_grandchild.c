#include <stdio.h>
#include <unistd.h>
#include <sys/wait.h>

int main(void)
{
    pid_t child = fork();

    if (child < 0) {
        perror("fork");
        return 1;
    }

    if (child == 0) {
        printf("Child: PID=%d PPID=%d\n", getpid(), getppid());

        pid_t grandchild = fork();

        if (grandchild < 0) {
            perror("grandchild fork");
            return 1;
        }

        if (grandchild == 0) {
            printf("Grandchild: PID=%d PPID=%d\n", getpid(), getppid());
        } else {
            wait(NULL);
        }
    } else {
        printf("Parent: PID=%d child=%d\n", getpid(), child);
        wait(NULL);
    }

    return 0;
}
