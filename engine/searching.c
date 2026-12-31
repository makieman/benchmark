#include <stdio.h>
#include <time.h>
#include "searching.h"

// linear search 
// try a small data set
# define SIZE 10000
# define TRIALS 10
# define ITERATIONS 1000

int   linear_search(const int number[], int size, int target)
{
    int i = 0;

    while(i < size)
    {
        if(number[i] == target)
        {
            return i;
        }
        i++;
    }
    return -1;
}

int binary_search(const int number[], int size, int target)
{
    int low = 0;
    int high = size - 1;

    while (low <= high)
    {
        int middle = low + (high - low) / 2;

        if (number[middle] == target)
        {
            return middle;
        }
        if (number[middle] < target)
        {
            low = middle + 1;
        }
        else
        {
            high = middle - 1;
        }
    }
    return -1;
}
// searching benchmark 
void searching_benchmark(int json_mode)
{   
    if (!json_mode)
    {
        printf("--- Searching Benchmark ---\n");
    }
    int number[SIZE];

    for(int i = 0; i < SIZE; i++)
    {
        number[i] = i + 1;
    }
    int target;
    if (!json_mode)
    {
        printf("Enter a target number to search for (1 to %d): ", SIZE);
    }
    if (scanf("%d", &target) != 1)
    {
        printf("Invalid target. Please enter a whole number between 1 and %d.\n", SIZE);
        int ch;
        while ((ch = getchar()) != '\n' && ch != EOF)
        {
        }
        return;
    }
    if (target < 1 || target > SIZE)
    {
        printf("Invalid target. Please enter a number between 1 and %d.\n", SIZE);
        return;
    }
     double linear_total = 0.0;
     double binary_total = 0.0;

     int linear_result = -1;
     int binary_result = -1;

     for (int trial = 0; trial < TRIALS; trial++)
     {
       clock_t clock_start = clock();

       for (int iteration = 0; iteration < ITERATIONS; iteration++)
       {
           linear_result = linear_search(number, SIZE, target);
       }

       clock_t clock_end = clock();
       double linear_time = (double)(clock_end - clock_start) / CLOCKS_PER_SEC;
       linear_total += linear_time;
     }
     double linear_average = linear_total / (TRIALS * ITERATIONS);

     for (int trial = 0; trial < TRIALS; trial++)
     {
       clock_t clock_start = clock();

       for (int iteration = 0; iteration < ITERATIONS; iteration++)
       {
           binary_result = binary_search(number, SIZE, target);
       }

       clock_t clock_end = clock();
       double binary_time = (double)(clock_end - clock_start) / CLOCKS_PER_SEC;
       binary_total += binary_time;
     }
     double binary_average = binary_total / (TRIALS * ITERATIONS);

     if (json_mode)
     {
         printf("{\"benchmark_type\":\"Searching\",\"target\":%d,"
                "\"algorithm_name\":\"Linear Search\","
                "\"execution_time\":%.9f}\n", target, linear_average);
         printf("{\"benchmark_type\":\"Searching\",\"target\":%d,"
                "\"algorithm_name\":\"Binary Search\","
                "\"execution_time\":%.9f}\n", target, binary_average);
         return;
     }

     printf("\n=== Searching Benchmark Results ===\n");
     printf("Dataset size: %d\n", SIZE);
     printf("Target: %d\n", target);
     printf("Trials: %d (%d searches each)\n\n", TRIALS, ITERATIONS);
     printf("%-18s %-14s %s\n", "Algorithm", "Result", "Average time");
     printf("%-18s %-14s %.9f seconds\n", "Linear Search",
            linear_result < 0 ? "Not found" : "Found", linear_average);
     if (linear_result >= 0)
     {
         printf("  Found at index: %d\n", linear_result);
     }
     printf("%-18s %-14s %.9f seconds\n", "Binary Search",
            binary_result < 0 ? "Not found" : "Found", binary_average);
     if (binary_result >= 0)
     {
         printf("  Found at index: %d\n", binary_result);
     }

     printf("\nComparison: ");
    if (linear_average < binary_average)
    {
        printf("Linear Search is faster.\n");
    }
    else if (binary_average < linear_average)
    {
        printf("Binary Search is faster.\n");
    }
    else
    {
        printf("Average times are tied at the timer's current resolution.\n");
    }
}