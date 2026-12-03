#include <stdio.h>

static void sorting_benchmark(void);
static void searching_benchmark(void);
static void matrix_benchmark(void);

int main(void)
{
    int choice = 0;

    printf("Welcome to BenchLab!\n");
    printf("Laptop benchmarking tool\n");

    for (;;)
    {
        int status;
        int ch;

        printf("\nSelect a benchmark to run:\n");
        printf("1. Sorting algorithm\n");
        printf("2. Searching algorithm\n");
        printf("3. Matrix algorithm\n");
        printf("4. Exit\n");
        printf("Enter your choice: ");

        status = scanf("%d", &choice);
        if (status == EOF)
        {
            printf("\n");
            break;
        }
        if (status != 1)
        {
            printf("Invalid input. Please enter a number between 1 and 4.\n");
            while ((ch = getchar()) != '\n' && ch != EOF)
            {
            }
            continue;
        }

        while ((ch = getchar()) != '\n' && ch != EOF)
        {
        }

        switch (choice)
        {
            case 1:
                sorting_benchmark();
                break;
            case 2:
                searching_benchmark();
                break;
            case 3:
                matrix_benchmark();
                break;
            case 4:
                printf("Thank you for using BenchLab!\n");
                return 0;
            default:
                printf("Invalid choice. Please select a number between 1 and 4.\n");
                break;
        }
    }

    return 0;
}

static void sorting_benchmark(void)
{
    printf("Sorting benchmark selected; implementation coming soon.\n");
}

static void searching_benchmark(void)
{
    printf("Searching benchmark selected; implementation coming soon.\n");
}

static void matrix_benchmark(void)
{
    printf("Matrix benchmark selected; implementation coming soon.\n");
}
