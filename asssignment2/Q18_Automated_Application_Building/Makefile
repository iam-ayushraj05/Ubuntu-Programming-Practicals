# Name: Ayush Raj | Registration No: 24E118A41
CC     = gcc
CFLAGS = -Wall -Wextra -g
TARGET = calc_app
OBJS   = main.o math.o

all: $(TARGET)

$(TARGET): $(OBJS)
	$(CC) $(CFLAGS) -o $(TARGET) $(OBJS)
	@echo "Build finished by Ayush Raj (24E118A41)"

main.o: main.c math.h
	$(CC) $(CFLAGS) -c main.c

math.o: math.c math.h
	$(CC) $(CFLAGS) -c math.c

clean:
	rm -f $(OBJS) $(TARGET)
