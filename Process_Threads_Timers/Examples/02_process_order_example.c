#include <stdio.h>
#include <unistd.h>
#include <sys/types.h>

int main(void)
{
    pid_t pid = fork();

    if (pid < 0) {
        perror("fork");
        return 1;
    }

    if (pid > 0) {
        printf("PARENT pid=%d child=%d\n", getpid(), pid);
        sleep(1);
        printf("PARENT %d EXIT\n", getpid());
    } else {
        printf("CHILD pid=%d parent=%d\n", getpid(), getppid());
        sleep(2);
        printf("CHILD %d EXIT parent=%d\n", getpid(), getppid());
    }

    return 0;
}
