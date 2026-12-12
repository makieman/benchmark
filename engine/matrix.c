#include <stdio.h>
#include <stdlib.h>
#include <time.h>

#include "matrix.h"

#difine SIZE 10000

# difine TRIALS 10

// matrix multiplication function

void multiply_matrices(
    const int A[],
    const int B[],
    int result [],
    int size
)

{
    for(int i =0; i < size; i++)
    {
        for(int j = 0; j < size; j++)
        {
            for(int k = 0; k < size; k++)
            {
                result[i * size + j] += A[i * size + k] * B[k * size + j];
            }
        }
    }
}