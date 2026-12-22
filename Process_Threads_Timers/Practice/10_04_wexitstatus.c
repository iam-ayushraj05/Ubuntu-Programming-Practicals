#include <stdio.h>
#include <stdlib.h>
#include <unistd.h>
#include <sys/wait.h>

int main(void)
{
    int status;
    pid_t pid = fork();

    if (pid < 0) {
        perror("fork");
        return 1;
    }

    if (pid == 0) {
        exit(10);
    }

    wait(&status);

    if (WIFEXITED(status)) {
        printf("WEXITSTATUS = %d\n", WEXITSTATUS(status));
    } else {
        printf("Child did not exit normally\n");
    }

    return 0;
}
