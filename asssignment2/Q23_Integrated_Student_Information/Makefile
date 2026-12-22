# Name: Ayush Raj | Registration No: 24E118A41
CC     = gcc
CFLAGS = -Wall -Wextra -g
OBJS   = main.o student.o

all: sis

sis: $(OBJS)
	$(CC) $(CFLAGS) -o sis $(OBJS)

main.o: main.c student.h
	$(CC) $(CFLAGS) -c main.c

student.o: student.c student.h
	$(CC) $(CFLAGS) -c student.c

test: sis
	bash run_tests.sh

debug: sis
	gdb -q -batch -ex "break db_add" -ex "run < test_input.txt" -ex "bt" -ex "info args" -ex "continue" ./sis

clean:
	rm -f $(OBJS) sis report.txt test_output.txt
