#include <stdio.h>
#include <stdlib.h>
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
        printf("Child: working for 3 seconds\n");
        sleep(3);
        printf("Child: terminating\n");
        exit(0);
    }

    printf("Parent: waiting for child\n");
    wait(NULL);
    printf("Parent: child has finished\n");
    return 0;
}
