#include <stdio.h>
#include <string.h>
#include "searching.h"

#include "matrix.h"


typedef struct {
    const char *name;
    double avg_time;
}sortingResult;
  // json result contaimig the all the 3 allgoritim result
double sorting_benchmark(void);
double  merge_sort_benchmark(void);
double insertion_sort(void);
void print_sorting_json(sortingResult results[], int count)
{
    for (int i = 0; i < count; i++)
    {
        printf(
            "{\"benchmark_type\":\"Sorting\","
            "\"algorithm_name\":\"%s\","
            "\"execution_time\":%.9f}\n",
            results[i].name,
            results[i].avg_time
        );
    }
}

int main(int argc, char *argv[])
{
    int json_mode = (argc > 1 && strcmp(argv[1], "--json") == 0);
    int choice = 0;

    if (!json_mode)
    {
        printf("Welcome to BenchLab!\n");
        printf("Laptop benchmarking tool\n");
    }

    for (;;)
    {
        int status;
        int ch;

        if (!json_mode)
        {
            printf("\nSelect a benchmark to run:\n");
            printf("1. Sorting algorithm\n");
            printf("2. Searching algorithm\n");
            printf("3. Matrix algorithm\n");
            printf("4. Exit\n");
            printf("Enter your choice: ");
        }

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
                    if (!json_mode)
                    {
                        printf("\n=== Sorting Benchmark Results ===\n\n");
                    }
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
                    if (json_mode)
                    {
                        print_sorting_json(results, 3);
                        return 0;
                    }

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
                searching_benchmark(json_mode);
                break;
            case 3:
                matrix_benchmark(json_mode);
                break;
            case 4:
                if (!json_mode)
                {
                    printf("Thank you for using BenchLab!\n");
                }
                return 0;
            default:
                printf("Invalid choice. Please select a number between 1 and 4 above .\n");
                break; 
        }
    }
 
    return 0;
}
