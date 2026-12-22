#include <stdio.h>
#include <unistd.h>
#include <stdlib.h>

int main(void)
{
    pid_t pid = fork();

    if (pid < 0) {
        perror("fork");
        return 1;
    }

    if (pid == 0) {
        sleep(2);
        printf("Child process finished: PID=%d\n", getpid());
    } else {
        printf("Parent exits without wait: PID=%d child=%d\n", getpid(), pid);
    }

    return 0;
}
