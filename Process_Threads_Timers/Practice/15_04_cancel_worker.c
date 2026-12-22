#include <stdio.h>
#include <unistd.h>
#include <pthread.h>

void *worker(void *arg)
{
    (void)arg;
    for (int i = 1; ; i++) {
        printf("Worker running: %d\n", i);
        sleep(1);
    }
    return NULL;
}

int main(void)
{
    pthread_t thread;

    pthread_create(&thread, NULL, worker, NULL);
    sleep(2);
    printf("Main: requesting cancellation\n");
    pthread_cancel(thread);
    pthread_join(thread, NULL);
    printf("Main: worker joined after cancellation request\n");

    return 0;
}
