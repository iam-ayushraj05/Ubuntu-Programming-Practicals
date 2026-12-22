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
        printf("Child: sleeping for 5 seconds\n");
        sleep(5);
        printf("Child: finished\n");
    } else {
        printf("Parent: sleeping for 2 seconds\n");
        sleep(2);
        printf("Parent: finished\n");
        wait(NULL);
    }

    return 0;
}
