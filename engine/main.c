#include <stdio.h>


typedef struct {
    const char *name;
    double avg_time;
}sortingResult;


double sorting_benchmark(void);
double  merge_sort_benchmark(void);
double insertion_sort(void);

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
                {
                    printf("\n=== Sorting Benchmark Results ===\n\n");
                double bubble_avg_time = sorting_benchmark();
                    double insertion_avg_time = insertion_sort();
                    double merge_avg_time = merge_sort_benchmark();
                    // adding a check to find if the benchmark faailed
                    if (bubble_avg_time < 0 || insertion_avg_time < 0 || merge_avg_time < 0)
                    {
                        printf("One or more sorting benchmarks failed. Please check the implementation.\n");
                        break;
                    }
                    sortingResult results[3] ={
                        {"Bubble Sort", bubble_avg_time},
                        {"Insertion Sort", insertion_avg_time},
                        {"Merge Sort", merge_avg_time}
                    };

                    for (int i = 0; i < 3; i++)
                    {
                        for(int j = i + 1; j < 3; j++)
                    {
                            if (results[i].avg_time > results[j].avg_time)
                            {
                                sortingResult temp = results[i];
                                results[i] = results[j];
                                results[j] = temp;
                            }
                    }
                    }

                    printf("Ranking (fastest to slowest)\n");
                    printf("%-6s %-18s %s\n", "Rank", "Algorithm", "Average time");
                    for (int i = 0; i < 3; i++)
                    {
                        printf("%-6d %-18s %.6f seconds\n",
                               i + 1, results[i].name, results[i].avg_time);
                    }                        
                }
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
                printf("Invalid choice. Please select a number between 1 and 4 above .\n");
                break;
        }
    }
 
    return 0;
}
static void searching_benchmark(void)
{
    printf("Searching benchmark selected; implementation coming soon.\n");
}

static void matrix_benchmark(void)
{
    printf("Matrix benchmark selected; implementation coming soon.\n");
}
