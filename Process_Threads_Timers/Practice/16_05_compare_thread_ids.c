#include <stdio.h>
#include <pthread.h>

void *worker(void *arg)
{
    (void)arg;
    return NULL;
}

int main(void)
{
    pthread_t t1, t2;

    pthread_create(&t1, NULL, worker, NULL);
    pthread_create(&t2, NULL, worker, NULL);

    if (pthread_equal(t1, t2)) {
        printf("Thread IDs are equal\n");
    } else {
        printf("Thread IDs are different\n");
    }

    pthread_join(t1, NULL);
    pthread_join(t2, NULL);
    return 0;
}
