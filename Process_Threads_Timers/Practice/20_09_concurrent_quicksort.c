#include <stdio.h>
#include <pthread.h>

#define MAX 100

int values[MAX];
int count;

typedef struct {
    int low;
    int high;
} Range;

void quicksort(int low, int high);

int partition(int low, int high)
{
    int pivot = values[high];
    int i = low - 1;

    for (int j = low; j < high; j++) {
        if (values[j] <= pivot) {
            i++;
            int temp = values[i];
            values[i] = values[j];
            values[j] = temp;
        }
    }

    int temp = values[i + 1];
    values[i + 1] = values[high];
    values[high] = temp;

    return i + 1;
}

void *sort_part(void *arg)
{
    Range *range = (Range *)arg;
    quicksort(range->low, range->high);
    return NULL;
}

void quicksort(int low, int high)
{
    if (low >= high) {
        return;
    }

    int pivot_index = partition(low, high);
    Range left = {low, pivot_index - 1};
    Range right = {pivot_index + 1, high};
    pthread_t left_thread, right_thread;
    int left_created = 0, right_created = 0;

    if (left.low < left.high &&
        pthread_create(&left_thread, NULL, sort_part, &left) == 0) {
        left_created = 1;
    }

    if (right.low < right.high &&
        pthread_create(&right_thread, NULL, sort_part, &right) == 0) {
        right_created = 1;
    }

    if (!left_created) {
        quicksort(left.low, left.high);
    }

    if (!right_created) {
        quicksort(right.low, right.high);
    }

    if (left_created) {
        pthread_join(left_thread, NULL);
    }

    if (right_created) {
        pthread_join(right_thread, NULL);
    }
}

int main(void)
{
    printf("Enter number of elements (1-%d): ", MAX);
    scanf("%d", &count);

    if (count < 1 || count > MAX) {
        printf("Invalid size\n");
        return 1;
    }

    for (int i = 0; i < count; i++) {
        printf("Enter element %d: ", i + 1);
        scanf("%d", &values[i]);
    }

    quicksort(0, count - 1);

    printf("Sorted array: ");
    for (int i = 0; i < count; i++) {
        printf("%d ", values[i]);
    }
    printf("\n");

    return 0;
}
