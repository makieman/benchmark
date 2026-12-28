from runner import run_benchmark

# function to display the benchmark menu 
def display_menu():
    print("\nBenchmark Menu:")
    print("1. Sorting Benchmark") 
    print("2. Searching Benchmark")
    print("3. Matrix benchmark")
    print("4. Exit")

def main():
    while True:
        #dispay the benchmark menu
        display_menu()

        choice = input("\nSelect a benchmark: ")
        if choice == "4":
            print("Exiting Benchalab. see ya!")
            break
#display the benchmark output based on the user choice
        if choice not in ("1", "2", "3"):
            print("Invalid choice. Please select a number between 1 and 4.")
            continue

        if choice == "2":
            target_input = input("enter a  number between 1 and 10000: ")
            if not target_input.isdigit():
                print("Please enter a valid whole number. ")
                continue
            target = int(target_input)
            if target < 1 or target >10000:
                print("Please enter a number between 1 and 10000.")
                continue
            output = run_benchmark(2, target)

        else:
            output = run_benchmark(int(choice))

        print("\nBenchmark Output:")
        print(output)

if __name__ == "__main__":
    main()