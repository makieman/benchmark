#include <stdio.h>
#include <time.h>
#include <stdlib.h>

// linear search 
// try a small data set
int number[] = { 10,20,30,40,50,60,70,80,90,100 };
int result = linear_search(number, 5 ,40);
printf("Found at index: %d\n", result);
int linear_search(int number[], int size, int target)
{
 int i = 0;

 while (i < size)
 {
    if (number[i] == target)
    {
        return i; // Target found, return index
    }
    i++;
 }
 return -1; // if target not found
}
