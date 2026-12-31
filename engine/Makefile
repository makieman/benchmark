CC = gcc
CFLAGS = -Wall -Wextra -std=c11
TARGET = benchmark.exe
SOURCES = main.c sorting.c searching.c matrix.c
HEADERS = matrix.h searching.h

.PHONY: all
all: $(TARGET)

$(TARGET): $(SOURCES) $(HEADERS) Makefile
	$(CC) $(CFLAGS) $(SOURCES) -o $(TARGET)

.PHONY: clean
clean:
	rm -f $(TARGET)
