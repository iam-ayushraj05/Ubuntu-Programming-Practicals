#include <stdio.h>
#include <pthread.h>

#define N 3

int matrix[N][N] = {
    {1, 2, 3},
    {4, 5, 6},
    {7, 8, 9}
};

int total = 0;
pthread_mutex_t lock;

void *sum_row(void *arg)
{
    int row = *(int *)arg;
    int local_sum = 0;

    for (int col = 0; col < N; col++) {
        local_sum += matrix[row][col];
    }

    pthread_mutex_lock(&lock);
    total += local_sum;
    pthread_mutex_unlock(&lock);

    printf("Row %d sum = %d\n", row, local_sum);
    return NULL;
}

int main(void)
{
    pthread_t threads[N];
    int rows[N];

    if (pthread_mutex_init(&lock, NULL) != 0) {
        fprintf(stderr, "Mutex initialization failed\n");
        return 1;
    }

    for (int i = 0; i < N; i++) {
        rows[i] = i;
        pthread_create(&threads[i], NULL, sum_row, &rows[i]);
    }

    for (int i = 0; i < N; i++) {
        pthread_join(threads[i], NULL);
    }

    printf("Total of all matrix elements = %d\n", total);
    pthread_mutex_destroy(&lock);
    return 0;
}
