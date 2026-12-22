#include <stdio.h>
#include <pthread.h>

#define N 3

int matrix[N][N] = {
    {1, 2, 3},
    {4, 5, 6},
    {7, 8, 9}
};

int row_sum[N];

void *sum_row(void *arg)
{
    int row = *(int *)arg;
    row_sum[row] = 0;

    for (int col = 0; col < N; col++) {
        row_sum[row] += matrix[row][col];
    }

    printf("Row %d sum = %d\n", row, row_sum[row]);
    return NULL;
}

int main(void)
{
    pthread_t threads[N];
    int rows[N];

    for (int i = 0; i < N; i++) {
        rows[i] = i;
        pthread_create(&threads[i], NULL, sum_row, &rows[i]);
    }

    for (int i = 0; i < N; i++) {
        pthread_join(threads[i], NULL);
    }

    return 0;
}
