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
        for (int i = 1; i <= 5; i++) {
            printf("Child loop: %d\n", i);
            sleep(1);
        }
    } else {
        for (int i = 1; i <= 5; i++) {
            printf("Parent loop: %d\n", i);
            sleep(1);
        }
        wait(NULL);
    }

    return 0;
}
