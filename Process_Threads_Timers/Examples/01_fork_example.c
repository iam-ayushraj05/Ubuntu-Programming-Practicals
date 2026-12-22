#include <stdio.h>
#include <unistd.h>
#include <sys/types.h>

int main(void)
{
    pid_t pid;

    printf("THIS IS %d  MY PARENT=%d\n", getpid(), getppid());

    pid = fork();

    if (pid > 0) {
        printf("THIS IS PROCESS %d  CHILD PID=%d\n", getpid(), pid);
    } else if (pid == 0) {
        printf("This is process %d  parent=%d\n", getpid(), getppid());
    } else {
        perror("fork");
        return 1;
    }

    return 0;
}
