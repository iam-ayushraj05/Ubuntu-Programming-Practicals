#include <stdio.h>
#include <pthread.h>

void *worker(void *arg)
{
    (void)arg;
    printf("Worker thread is running\n");
    return NULL;
}

int main(void)
{
    pthread_t thread;
    pthread_attr_t attr;

    if (pthread_attr_init(&attr) != 0) {
        fprintf(stderr, "pthread_attr_init failed\n");
        return 1;
    }

    if (pthread_create(&thread, &attr, worker, NULL) != 0) {
        fprintf(stderr, "pthread_create failed\n");
        pthread_attr_destroy(&attr);
        return 1;
    }

    pthread_join(thread, NULL);
    pthread_attr_destroy(&attr);
    return 0;
}
