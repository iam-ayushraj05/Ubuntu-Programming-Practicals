#include <stdio.h>
#include <stdlib.h>
#include <sys/time.h>
#include <time.h>

int main(void)
{
    struct timeval t;

    if (gettimeofday(&t, NULL) == -1) {
        perror("gettimeofday");
        return 1;
    }

    printf("sec=%ld usec=%ld\n", (long)t.tv_sec, (long)t.tv_usec);
    printf("%s", ctime(&t.tv_sec));

    return 0;
}
