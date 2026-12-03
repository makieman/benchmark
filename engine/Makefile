CC = gcc
CFLAGS = -Wall -Wextra -std=c11
TARGET = main.exe

.PHONY: all
all: $(TARGET)

$(TARGET): main.c Makefile
	$(CC) $(CFLAGS) main.c -o $(TARGET)
