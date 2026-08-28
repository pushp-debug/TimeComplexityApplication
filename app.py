"""
Time Complexity Analyzer
Analyzes common array operations and displays their
time complexity.

Project: TimeComplexityApp
"""


def display_array(arr):
    print("\nArray:", arr)
    print("Array Size (n):", len(arr))


def linear_search(arr, target):
    operations = 0

    for i in range(len(arr)):
        operations += 1

        if arr[i] == target:
            return i, operations

    return -1, operations


def find_maximum(arr):
    operations = 0

    maximum = arr[0]

    for i in range(1, len(arr)):
        operations += 1

        if arr[i] > maximum:
            maximum = arr[i]

    return maximum, operations


def bubble_sort(arr):
    arr = arr.copy()
    operations = 0

    n = len(arr)

    for i in range(n):
        for j in range(0, n - i - 1):
            operations += 1

            if arr[j] > arr[j + 1]:
                arr[j], arr[j + 1] = arr[j + 1], arr[j]

    return arr, operations


def selection_sort(arr):
    arr = arr.copy()
    operations = 0

    n = len(arr)

    for i in range(n):

        minimum = i

        for j in range(i + 1, n):
            operations += 1

            if arr[j] < arr[minimum]:
                minimum = j

        arr[i], arr[minimum] = arr[minimum], arr[i]

    return arr, operations


def insertion_sort(arr):
    arr = arr.copy()
    operations = 0

    for i in range(1, len(arr)):

        key = arr[i]
        j = i - 1

        while j >= 0:
            operations += 1

            if arr[j] > key:
                arr[j + 1] = arr[j]
                j -= 1
            else:
                break

        arr[j + 1] = key

    return arr, operations


def binary_search(arr, target):
    """
    Binary search requires a sorted array.
    """

    left = 0
    right = len(arr) - 1
    operations = 0

    while left <= right:

        operations += 1

        middle = (left + right) // 2

        if arr[middle] == target:
            return middle, operations

        elif arr[middle] < target:
            left = middle + 1

        else:
            right = middle - 1

    return -1, operations


def show_complexity(name, best, average, worst):
    print("\n" + "=" * 55)
    print("TIME COMPLEXITY ANALYSIS")
    print("=" * 55)

    print("Algorithm :", name)
    print("Best Case :", best)
    print("Average   :", average)
    print("Worst Case:", worst)

    print("=" * 55)


def main():

    print("=" * 55)
    print("           TIME COMPLEXITY ANALYZER")
    print("=" * 55)

    # Input array
    user_input = input("\nEnter array elements separated by spaces: ")

    try:
        arr = list(map(int, user_input.split()))
    except ValueError:
        print("Please enter only integer values.")
        return

    if len(arr) == 0:
        print("Array cannot be empty.")
        return

    display_array(arr)

    while True:

        print("\nChoose an operation:")
        print("1. Linear Search")
        print("2. Binary Search")
        print("3. Find Maximum")
        print("4. Bubble Sort")
        print("5. Selection Sort")
        print("6. Insertion Sort")
        print("7. Exit")

        choice = input("\nEnter choice: ")

        # Linear Search
        if choice == "1":

            target = int(input("Enter element to search: "))

            index, operations = linear_search(arr, target)

            if index != -1:
                print(f"\nElement found at index {index}.")
            else:
                print("\nElement not found.")

            print("Operations performed:", operations)

            show_complexity(
                "Linear Search",
                "O(1)",
                "O(n)",
                "O(n)"
            )

        # Binary Search
        elif choice == "2":

            sorted_arr = sorted(arr)

            print("\nSorted array:", sorted_arr)

            target = int(input("Enter element to search: "))

            index, operations = binary_search(sorted_arr, target)

            if index != -1:
                print(f"\nElement found at index {index}.")
            else:
                print("\nElement not found.")

            print("Operations performed:", operations)

            show_complexity(
                "Binary Search",
                "O(1)",
                "O(log n)",
                "O(log n)"
            )

        # Find Maximum
        elif choice == "3":

            maximum, operations = find_maximum(arr)

            print("\nMaximum element:", maximum)
            print("Operations performed:", operations)

            show_complexity(
                "Finding Maximum",
                "O(n)",
                "O(n)",
                "O(n)"
            )

        # Bubble Sort
        elif choice == "4":

            sorted_arr, operations = bubble_sort(arr)

            print("\nOriginal array:", arr)
            print("Sorted array:", sorted_arr)
            print("Operations performed:", operations)

            show_complexity(
                "Bubble Sort",
                "O(n)",
                "O(n²)",
                "O(n²)"
            )

        # Selection Sort
        elif choice == "5":

            sorted_arr, operations = selection_sort(arr)

            print("\nOriginal array:", arr)
            print("Sorted array:", sorted_arr)
            print("Operations performed:", operations)

            show_complexity(
                "Selection Sort",
                "O(n²)",
                "O(n²)",
                "O(n²)"
            )

        # Insertion Sort
        elif choice == "6":

            sorted_arr, operations = insertion_sort(arr)

            print("\nOriginal array:", arr)
            print("Sorted array:", sorted_arr)
            print("Operations performed:", operations)

            show_complexity(
                "Insertion Sort",
                "O(n)",
                "O(n²)",
                "O(n²)"
            )

        # Exit
        elif choice == "7":

            print("\nThank you for using Time Complexity Analyzer!")
            break

        else:
            print("\nInvalid choice. Please try again.")


if __name__ == "__main__":
    main()