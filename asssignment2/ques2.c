#include <stdio.h>
#include <time.h>
#include <stdlib.h>

struct timeval t;

int main()
{
    int r;
    t.tv_sec = 123456789;
    t.tv_usec = 0;

    r = settimeofday(&t, NULL);
    if (!r)
    {
        printf("settimeofday() failed\n");
        exit(1);
    }
    gettimeofday(&t, NULL);
    printf("sec=%ld usec=%ld\n", t.tv_sec, t.tv_usec);
    printf("%s", ctime(&t.tv_sec));
    return 0;
}
