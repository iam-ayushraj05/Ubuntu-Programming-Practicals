#include <stdio.h>
#include <pthread.h>

void *worker(void *arg)
{
    int value = *(int *)arg;
    printf("Worker received: %d\n", value);
    return NULL;
}

int main(void)
{
    pthread_t thread;
    int value = 42;

    if (pthread_create(&thread, NULL, worker, &value) != 0) {
        perror("pthread_create");
        return 1;
    }

    pthread_join(thread, NULL);
    return 0;
}
