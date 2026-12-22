#include <stdio.h>
#include <time.h>

int main(void)
{
    time_t start, end;

    start = time(NULL);
    printf("start=%ld\n", (long)start);

    for (volatile long i = 0; i < 123456789L; i++) {
        /* Small demonstration workload. */
    }

    end = time(NULL);
    printf("end=%ld time=%ld\n", (long)end, (long)(end - start));

    return 0;
}
