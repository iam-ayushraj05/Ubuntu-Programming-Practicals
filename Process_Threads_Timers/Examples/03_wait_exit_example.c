#include <stdio.h>
#include <stdlib.h>
#include <unistd.h>
#include <sys/types.h>
#include <sys/wait.h>

int main(void)
{
    pid_t pid;
    int status;

    pid = fork();

    if (pid < 0) {
        perror("fork");
        return 1;
    }

    if (pid > 0) {
        printf("PARENT %d WAITS FOR CHILD %d TO DIE\n", getpid(), pid);
        wait(&status);
        printf("DEAD CHILD=%d, status=0x%04x\n", pid, status);
        if (WIFEXITED(status)) {
            printf("Child exit value = %d\n", WEXITSTATUS(status));
        }
    } else {
        printf("Child %d dies by exit(VALUE)\n", getpid());
        exit(100);
    }

    return 0;
}
