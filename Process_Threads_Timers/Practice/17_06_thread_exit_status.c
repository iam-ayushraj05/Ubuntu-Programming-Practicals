#include <stdio.h>
#include <pthread.h>
#include <stdint.h>

void *worker(void *arg)
{
    (void)arg;
    pthread_exit((void *)(intptr_t)25);
}

int main(void)
{
    pthread_t thread;
    void *status = NULL;

    pthread_create(&thread, NULL, worker, NULL);
    pthread_join(thread, &status);

    printf("Thread returned status: %ld\n", (long)(intptr_t)status);
    return 0;
}
