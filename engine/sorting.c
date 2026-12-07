#include <stdio.h>
#include <time.h>
#include <stdlib.h>

// creating a sorting function
#define SIZE 10000
void merge_sort(int *numbers,int *temp, int left, int right);
void merge(int *numbers, int *temp, int left ,int mid, int right);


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

    printf("first 10 numbers: ");
    for (int i = 0; i < 10; i++)
    {
        printf("%d ", numbers[i]);
    }
    printf("\nExecution Time: %f seconds\n", execution_time);
}
void insertion_sort(void)
{
int numbers[SIZE];

int size = SIZE;
for (int i = 0; i < size; i++)
{
    numbers[i] = SIZE - i;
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
    printf("-- Insertion Sort Results --\n");

    printf("First 10 numbers after sorting: ");
printf("First 10 numbers after sorting: ");

for (int i = 0; i < 10; i++)
{
    printf("%d ", numbers[i]);
}

printf("\nExecution Time: %.6f seconds\n", time_taken);
}


// Function declarations
void merge_sort(int numbers[], int temp[], int left, int right)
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
            temp[k] = numbers[i];
            i++;
        }
        else
        {
            temp[k] = numbers[j];
            j++;
        }

        k++;
    }

    while (i <= mid)
    {
        temp[k] = numbers[i];
        i++;
        k++;
    }

    while (j <= right)
    {
        temp[k] = numbers[j];
        j++;
        k++;
    }

    for (int x = left; x <= right; x++)
    {
        numbers[x] = temp[x];
    }
}

void merge_sort_benchmark(void)
{
    // allocate memory for the numbers and temp arrays
    int *numbers = malloc(SIZE * sizeof(int)); 
    int *temp = malloc(SIZE * sizeof(int));
    if ( numbers == NULL || temp == NULL)
    {
        printf("Not enough memory to allocate\n");
        free(numbers);
        free(temp);

        return;
    }
    for (int i = 0; i < SIZE; i++)
    {
        numbers[i] = SIZE - i;
    }
    // start the clock 
    clock_t start = clock();

    // run the merge sort algorithm
    merge_sort(numbers, temp, 0, SIZE - 1);
    // stp the clock
    clock_t end = clock();
    double time_taken = (double)(end - start) / CLOCKS_PER_SEC;
    printf("Dataset size: %d\n", SIZE);
    printf("First  10 numbers after sorting: ");
    for (int i = 0; i < 10; i++)
    {
        printf("%d ", numbers[i]);
    }
    printf("\nExecution Time: %f seconds\n", time_taken);
    // free the allocated memory
    free(numbers);
    free(temp);
}

