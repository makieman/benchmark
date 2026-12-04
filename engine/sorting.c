#include <stdio.h>
#include <time.h>

// creating a sorting function
#define SIZE 100000
void sorting_benchmark(void)
{
    printf("-- Sorting Benchmark --\n");
    
    int numbers[SIZE];
    for(int i = 0; i < SIZE; i++)
    {   // fill the array with numbers in reverse order
        numbers[i] = SIZE - i; 
    }
    int size = SIZE;
    clock_t start_time = clock();
    for (int i = 0; i < size -1; i ++)
    {
        for (int j = 0; j < size - i - 1; j++)
        {
            if (numbers[j] > numbers[j + 1])
            {
                int temp = numbers[j];
                numbers[j] = numbers[j + 1];
                numbers[j + 1] = temp;
            }        
        }           
    } 
    clock_t end_time = clock();
    // calculation for exacution time if it a fraction of a second
    double execution_time = (double)(end_time - start_time) / (CLOCKS_PER_SEC);
    // printing the execution time using a for loop 
    for (int i = 0; i < size; i++)
    {
        printf("%d ", numbers[i]);
    }
    printf("\nExecution Time: %f seconds\n", execution_time);
}
