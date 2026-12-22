#include <stdio.h>
#include <stdlib.h>
#include <pthread.h>

void *worker(void *arg)
{
    int value = *(int *)arg;

    printf("Worker thread: received %d\n", value);
    return NULL;
}

int main(void)
{
    pthread_t tid;
    int value = 25;
    int rc;

    rc = pthread_create(&tid, NULL, worker, &value);
    if (rc != 0) {
        fprintf(stderr, "pthread_create failed: %d\n", rc);
        return 1;
    }

    rc = pthread_join(tid, NULL);
    if (rc != 0) {
        fprintf(stderr, "pthread_join failed: %d\n", rc);
        return 1;
    }

    printf("Main thread: worker has completed\n");
    return 0;
}
