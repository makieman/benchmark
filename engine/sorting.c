#include <stdio.h>
#include <time.h>
#include <stdlib.h>

// creating a sorting function
#define SIZE 10000
#define TRIALS 10    
typedef struct {
    const char *name;
    double avg_time;
}sortingResult;    
void merge_sort(int *numbers,int *temp, int left, int right);
void merge(int *numbers, int *temp, int left ,int mid, int right);


double sorting_benchmark(void)
{
    printf("-- Bubble Sort Benchmark --\n");

    int numbers[SIZE];
    int size = SIZE;

    double total_time = 0.0;

    // Repeat the algorithm 10 times
    for (int trial = 0; trial < 10; trial++)
    {
        // Reset the array before each trial
        for (int i = 0; i < size; i++)
        {
            numbers[i] = SIZE - i; 
        }

        clock_t start_time = clock();

        // Bubble Sort algorithm
        for (int i = 0; i < size - 1; i++)
        {
            for (int m = 0; m < size - i - 1; m++)
            {
                if (numbers[m] > numbers[m + 1])
                {
                    int temp = numbers[m];
                    numbers[m] = numbers[m + 1];
                    numbers[m + 1] = temp;
                }
            }
        }

        clock_t end_time = clock();

        double execution_time = 
            (double)(end_time - start_time) / CLOCKS_PER_SEC;

        total_time += execution_time;
    }

    double average_time = total_time / 10;

    printf("First 10 numbers: ");

    for (int i = 0; i < 10; i++)
    {
        printf("%d ", numbers[i]);
    }

    printf("\nAverage Execution Time: %.6f seconds\n", average_time);
    return average_time;
}
double insertion_sort(void)
{
int numbers[SIZE];

int size = SIZE;
double total_time = 0.0;

for (int trial = 0; trial < 10; trial++)
{
    // Reset the array before each trial
    for (int i = 0; i < size; i++)
    {
        numbers[i] = size - i;
    }
    clock_t start_time = clock();
    for(int i = 1; i < size; i++)
    {
        int key = numbers[i];
        int m = i - 1;
        while (m >= 0 && numbers[m] > key)
        {
            // move the larger number to the right
            numbers[m + 1] = numbers[m];
            m--;
        }
        // insert the larger number in the correct position
        numbers[m + 1] = key;
    }
    clock_t end = clock();
    double time_taken = (double)(end - start_time) / CLOCKS_PER_SEC;
    total_time += time_taken;
}
    double average_time = total_time / 10;
    printf("-- Insertion Sort Results --\n");
    printf("Average time taken over 10 runs: %f seconds\n", average_time);
    printf("First 10 numbers after sorting: ");
    for (int i = 0; i < 10; i++)
    {
        printf("%d ", numbers[i]);
    }
    printf("\n");
    return average_time;
}

// Function declarations
void merge_sort(int numbers[], int temp[], int left, int right)
//
{
    if (left >= right)
    {
        return;
    }

    int mid = left + (right - left) / 2;

    merge_sort(numbers, temp, left, mid);

    merge_sort(numbers, temp, mid + 1, right);

    merge(numbers, temp, left, mid, right);
}

void merge(int numbers[], int temp[], int left, int mid, int right)
{
    int i = left;
    int j = mid + 1;
    int k = left;

    while (i <= mid && j <= right)
    {
        if (numbers[i] <= numbers[j])
        {
            temp[k] = numbers[i++];
        }
        else
        {
            temp[k] = numbers[j++];
        }
        k++;
    }

    while (i <= mid)
    {
        temp[k++] = numbers[i++];
    }

    while (j <= right)
    {
        temp[k++] = numbers[j++];
    }

    for (int x = left; x <= right; x++)
    {
        numbers[x] = temp[x];
    }
}


double merge_sort_benchmark(void)
{
    int *numbers = malloc(SIZE * sizeof(int));
    int *temp = malloc(SIZE * sizeof(int));

    if (numbers == NULL || temp == NULL)
    {
        printf("Not enough memory to allocate\n");
        free(numbers);
        free(temp);
        return -1.0;
    }

    double total_time = 0.0;

    for (int trial = 0; trial < 10; trial++)
    {
        // Reset the dataset
        for (int i = 0; i < SIZE; i++)
        {
            numbers[i] = SIZE - i;
        }

        clock_t start = clock();

        merge_sort(numbers, temp, 0, SIZE - 1);

        clock_t end = clock();

        double time_taken =
            (double)(end - start) / CLOCKS_PER_SEC;

        total_time += time_taken;
    }

    double average_time = total_time / 10;

    printf("-- Merge Sort Results --\n");
    printf("Dataset size: %d\n", SIZE);
    printf("First 10 numbers: ");

    for (int i = 0; i < 10; i++)
    {
        printf("%d ", numbers[i]);
    }

    printf("\nAverage Execution Time: %.6f seconds\n",
           average_time);
    free(numbers);
    free(temp);
    return average_time;
}