#include <stdio.h>
#include <stdlib.h>
#include <time.h>

#include "matrix.h"

#define SIZE 128
#define TRIALS 10

static void multiply_matrices(
    const int *a,
    const int *b,
    int *result,
    int size
)
{
    for (int i = 0; i < size; i++)
    {
        for (int j = 0; j < size; j++)
        {
            for (int k = 0; k < size; k++)
            {
                result[i * size + j] += a[i * size + k] * b[k * size + j];
            }
        }
    }
}

void matrix_benchmark(int json_mode)
{
    const size_t matrix_elements = (size_t)SIZE * SIZE;
    int *a = malloc(matrix_elements * sizeof *a);
    int *b = malloc(matrix_elements * sizeof *b);
    int *result = malloc(matrix_elements * sizeof *result);

    if (a == NULL || b == NULL || result == NULL)
    {
        printf("Not enough memory for the matrix benchmark.\n");
        free(a);
        free(b);
        free(result);
        return;
    }

    for (size_t i = 0; i < matrix_elements; i++)
    {
        a[i] = (int)(i % 5) + 1;
        b[i] = (int)((i + 1) % 5) + 1;
    }

    double total_time = 0.0;

    if (!json_mode)
    {
        printf("--- Matrix Benchmark ---\n");
        printf("Matrix size: %d x %d\n", SIZE, SIZE);
        printf("Number of trials: %d\n", TRIALS);
    }

    for (int trial = 0; trial < TRIALS; trial++)
    {
        for (size_t i = 0; i < matrix_elements; i++)
        {
            result[i] = 0;
        }

        clock_t start = clock();
        multiply_matrices(a, b, result, SIZE);
        clock_t end = clock();

        total_time += (double)(end - start) / CLOCKS_PER_SEC;
    }

    double avarage_time = total_time / TRIALS;
    if (json_mode)
    {
        printf("{\"benchmark_type\":\"Matrix\","
               "\"algorithm_name\":\"Matrix Multiplication\","
               "\"execution_time\":%.9f}\n",
               avarage_time);
    }
    else
    {
        printf("\nTop-left 3 x 3 section of result:\n");
        for (int i = 0; i < 3; i++)
        {
            for (int j = 0; j < 3; j++)
            {
                printf("%6d", result[i * SIZE + j]);
            }
            printf("\n");
        }
        printf("\nAverage time for matrix multiplication: %.6f seconds\n",
               avarage_time);
    }

    free(a);
    free(b);
    free(result);
}
