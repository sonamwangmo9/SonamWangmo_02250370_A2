import random
import sys


sys.setrecursionlimit(3000)

def bubble_sort_student_names(names):
    """
    Perform bubble sort on student names (alphabetical order).
    
    Args:
        names: List of student names
    
    Returns:
        tuple: (sorted_list, swaps_count, passes_count)
    """
    n = len(names)
    arr = names.copy()
    swaps = 0
    passes = 0
    
    for i in range(n):
        passes += 1
        swapped = False
        
        for j in range(0, n - i - 1):
            if arr[j] > arr[j + 1]:
                # Swap elements
                arr[j], arr[j + 1] = arr[j + 1], arr[j]
                swaps += 1
                swapped = True
        
        
        if not swapped:
            break
    
    return arr, swaps, passes

def insertion_sort_scores(scores):
    """
    Perform insertion sort on test scores (ascending order).
    
    Args:
        scores: List of test scores
    
    Returns:
        tuple: (sorted_list, comparisons_count, shifts_count)
    """
    arr = scores.copy()
    comparisons = 0
    shifts = 0
    
    for i in range(1, len(arr)):
        key = arr[i]
        j = i - 1
        
        while j >= 0:
            comparisons += 1
            if arr[j] > key:
                arr[j + 1] = arr[j]
                shifts += 1
                j -= 1
            else:
                break
        
        arr[j + 1] = key
    
    return arr, comparisons, shifts

def quick_sort_prices(prices, recursive_calls=0):
    """
    Perform quick sort on book prices (ascending order).
    
    Args:
        prices: List of book prices
        recursive_calls: Counter for recursive calls
    
    Returns:
        tuple: (sorted_list, total_recursive_calls)
    """
    if len(prices) <= 1:
        return prices, recursive_calls
    
    
    pivot = prices[len(prices) // 2]
    
    left = [x for x in prices if x < pivot]
    middle = [x for x in prices if x == pivot]
    right = [x for x in prices if x > pivot]
    
  
    sorted_left, recursive_calls = quick_sort_prices(left, recursive_calls + 1)
    sorted_right, recursive_calls = quick_sort_prices(right, recursive_calls + 1)
    
    return sorted_left + middle + sorted_right, recursive_calls

def display_menu():
    """Display the main menu options."""
    print("\n" + "="*60)
    print("               SORTING ALGORITHMS PROGRAM")
    print("="*60)
    print("1. Bubble Sort - Sort Student Names (Alphabetically)")
    print("2. Insertion Sort - Sort Test Scores (Ascending)")
    print("3. Quick Sort - Sort Book Prices (Ascending)")
    print("4. Exit")
    print("="*60)

def generate_sample_data():
    """Generate and return the hardcoded sample data."""
    
   
    student_names = [
        "Emma Johnson", "Noah Smith", "Olivia Brown", "Liam Davis", "Ava Miller",
        "William Wilson", "Sophia Moore", "Mason Taylor", "Isabella Anderson", "James Thomas",
        "Mia Jackson", "Benjamin White", "Charlotte Harris", "Lucas Martin", "Amelia Thompson"
    ]
    # 20 Test Scores for Insertion Sort (random between 50-100)
    test_scores = [random.randint(50, 100) for _ in range(20)]
    
    # 15 Book Prices for Quick Sort (random between 5.00-50.00)
    book_prices = [round(random.uniform(5.00, 50.00), 2) for _ in range(15)]
    
    return student_names, test_scores, book_prices

def demonstrate_bubble_sort(names):
    """Demonstrate bubble sort with detailed output."""
    print("\n" + "="*50)
    print("           BUBBLE SORT - STUDENT NAMES")
    print("="*50)
    print(f"Original List: {names}")
    
    sorted_names, swaps, passes = bubble_sort_student_names(names)
    
    print(f"Sorted List (Alphabetical): {sorted_names}")
    print(f"Number of Swaps: {swaps}")
    print(f"Number of Passes: {passes}")
    print("="*50)

def demonstrate_insertion_sort(scores):
    """Demonstrate insertion sort with detailed output."""
    print("\n" + "="*50)
    print("           INSERTION SORT - TEST SCORES")
    print("="*50)
    print(f"Original List: {scores}")
    
    sorted_scores, comparisons, shifts = insertion_sort_scores(scores)
    
    print(f"Sorted List (Ascending): {sorted_scores}")
    print(f"Top 5 Scores: {sorted_scores[-5:][::-1]}")  # Show top 5 highest scores
    print(f"Number of Comparisons: {comparisons}")
    print(f"Number of Shifts: {shifts}")
    print("="*50)

def demonstrate_quick_sort(prices):
    """Demonstrate quick sort with detailed output."""
    print("\n" + "="*50)
    print("           QUICK SORT - BOOK PRICES")
    print("="*50)
    print(f"Original List: {prices}")
    
    sorted_prices, recursive_calls = quick_sort_prices(prices)
    
    print(f"Sorted List (Ascending): {sorted_prices}")
    print(f"Number of Recursive Calls: {recursive_calls}")
    print("="*50)

def show_algorithm_explanation():
    """Display brief explanations of each sorting algorithm."""
    print("\n" + "="*60)
    print("           ALGORITHM EXPLANATIONS")
    print("="*60)
    print("1. BUBBLE SORT:")
    print("   - Repeatedly steps through the list, compares adjacent elements")
    print("   - Swaps them if they are in the wrong order")
    print("   - Continues until no swaps are needed")
    print("   - Time Complexity: O(n²)")
    
    print("\n2. INSERTION SORT:")
    print("   - Builds the final sorted array one item at a time")
    print("   - Takes each element and inserts it into its correct position")
    print("   - Efficient for small data sets")
    print("   - Time Complexity: O(n²)")
    
    print("\n3. QUICK SORT:")
    print("   - Divide and conquer algorithm")
    print("   - Picks an element as pivot and partitions the array")
    print("   - Recursively sorts the sub-arrays")
    print("   - Time Complexity: O(n log n) average case")
    print("="*60)

def main():
    """Main program function."""
    
    # Generate sample data
    student_names, test_scores, book_prices = generate_sample_data()
    
    print("Welcome to the Sorting Algorithms Program!")
    print("\nSample Data Generated:")
    print(f"- 15 Student Names: {student_names}")
    print(f"- 20 Test Scores: {test_scores}")
    print(f"- 15 Book Prices: {book_prices}")
    
    while True:
        display_menu()
        
        try:
            choice = int(input("\nEnter your choice (1-4): "))
            
            if choice == 1:
                
                demonstrate_bubble_sort(student_names)
                
            elif choice == 2:
             
                demonstrate_insertion_sort(test_scores)
                
            elif choice == 3:
               
                demonstrate_quick_sort(book_prices)
                
            elif choice == 4:
                print("\nThank you for using the Sorting Algorithms Program!")
                print("Goodbye!")
                break
                
            else:
                print("Invalid choice! Please enter a number between 1 and 4.")
            
            
            if choice != 4:
                print("\nOptions:")
                print("1. Perform another sort operation")
                print("2. View algorithm explanations")
                print("3. Exit")
                
                try:
                    sub_choice = int(input("Enter your choice (1-3): "))
                    
                    if sub_choice == 2:
                        show_algorithm_explanation()
                    elif sub_choice == 3:
                        print("\nThank you for using the Sorting Algorithms Program!")
                        print("Goodbye!")
                        break
                    
                except ValueError:
                    print("Invalid input! Returning to main menu...")
                    
        except ValueError:
            print("Error: Please enter a valid number (1-4)")


def demonstrate_sorting_step_by_step():
    """Demonstrate each sorting algorithm with step-by-step output."""
    
    print("\n" + "="*60)
    print("           STEP-BY-STEP DEMONSTRATION")
    print("="*60)
    
    
    demo_names = ["Charlie", "Alice", "Bob"]
    demo_scores = [85, 60, 95]
    demo_prices = [25.50, 15.75, 30.25]
    
    print("\n1. BUBBLE SORT DEMONSTRATION:")
    print(f"   Original: {demo_names}")
    sorted_demo, _, _ = bubble_sort_student_names(demo_names)
    print(f"   Sorted: {sorted_demo}")
    
    print("\n2. INSERTION SORT DEMONSTRATION:")
    print(f"   Original: {demo_scores}")
    sorted_demo, _, _ = insertion_sort_scores(demo_scores)
    print(f"   Sorted: {sorted_demo}")
    
    print("\n3. QUICK SORT DEMONSTRATION:")
    print(f"   Original: {demo_prices}")
    sorted_demo, _ = quick_sort_prices(demo_prices)
    print(f"   Sorted: {sorted_demo}")
    print("="*60)

if __name__ == "__main__":
    
    main()