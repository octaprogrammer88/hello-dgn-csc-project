# DGN High School Computer Science Club
# Hello World and Selection Sort Demo


# Function: Print Hello World and ASCII Graphics
def print_hello():

    print("==========================================")
    print("|                                        |")
    print("|   DDDDD     GGGG    N   N               |")
    print("|   D    D   G        NN  N               |")
    print("|   D    D   G  GGG   N N N               |")
    print("|   D    D   G    G   N  NN               |")
    print("|   DDDDD     GGGG    N   N               |")
    print("|                                        |")
    print("|   Hello, DGN Computer Science Club!     |")
    print("|                                        |")
    print("==========================================")


# Function: Selection Sort
def selection_sort(numbers):

    n = len(numbers)

    for i in range(n - 1):

        # Find the smallest number in the unsorted list
        min_index = i

        for j in range(i + 1, n):
            if numbers[j] < numbers[min_index]:
                min_index = j

        # Swap the two numbers
        temp = numbers[i]
        numbers[i] = numbers[min_index]
        numbers[min_index] = temp


# ==========================================
# Main Program
# ==========================================

# Print the welcome message
print_hello()

# Create a list of 20 unsorted numbers
numbers = [42, 17, 8, 99, 23, 56, 4, 71, 35, 12,
           88, 3, 64, 29, 51, 19, 76, 45, 1, 33]

# Display the original list
print("\nBefore sorting:")
print(numbers)

# Call the selection sort function
selection_sort(numbers)

# Display the sorted list
print("\nAfter sorting:")
print(numbers)

print("\nProgram complete!")