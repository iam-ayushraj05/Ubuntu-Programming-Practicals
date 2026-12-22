#include <stdio.h>
#include <stdlib.h>
#include <unistd.h>
#include <sys/wait.h>

int main(void)
{
    pid_t pid = fork();
    int status;

    if (pid < 0) {
        perror("fork");
        return 1;
    }

    if (pid == 0) {
        exit(10);
    }

    wait(&status);
    if (WIFEXITED(status)) {
        printf("Child exit status = %d\n", WEXITSTATUS(status));
    }

    return 0;
}
