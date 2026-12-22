#include <stdio.h>
#include <unistd.h>
#include <pthread.h>

void *worker(void *arg)
{
    (void)arg;
    printf("Worker: started\n");
    sleep(2);
    printf("Worker: finished\n");
    return NULL;
}

int main(void)
{
    pthread_t thread;

    pthread_create(&thread, NULL, worker, NULL);
    printf("Main: before pthread_join()\n");
    pthread_join(thread, NULL);
    printf("Main: after pthread_join()\n");

    return 0;
}
