#include <stdio.h>
#include <pthread.h>

void *worker(void *arg)
{
    int value = *(int *)arg;
    printf("Thread received value %d\n", value);
    return NULL;
}

int main(void)
{
    pthread_t t1, t2;
    int a = 10, b = 20;

    pthread_create(&t1, NULL, worker, &a);
    pthread_create(&t2, NULL, worker, &b);

    pthread_join(t1, NULL);
    pthread_join(t2, NULL);
    return 0;
}
