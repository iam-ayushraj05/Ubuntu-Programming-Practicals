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

    if (pid == 0) {
        printf("I am the Child Process\n");
    } else {
        printf("I am the Parent Process\n");
    }

    return 0;
}
