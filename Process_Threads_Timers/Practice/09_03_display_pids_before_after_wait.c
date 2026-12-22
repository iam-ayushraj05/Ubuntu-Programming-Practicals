#include <stdio.h>
#include <unistd.h>
#include <sys/wait.h>

int main(void)
{
    pid_t pid = fork();

    if (pid < 0) {
        perror("fork");
        return 1;
    }

    if (pid == 0) {
        printf("Child before exit: PID=%d PPID=%d\n", getpid(), getppid());
    } else {
        printf("Parent before wait: PID=%d child=%d\n", getpid(), pid);
        wait(NULL);
        printf("Parent after wait: PID=%d\n", getpid());
    }

    return 0;
}
