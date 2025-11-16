def linear_search_student_id(student_ids, target_id):
    """
    Perform linear search to find a student ID in the list.
    
    Args:
        student_ids: List of student IDs
        target_id: The student ID to search for
    
    Returns:
        Position (1-indexed) if found, -1 if not found
    """
    for i in range(len(student_ids)):
        if student_ids[i] == target_id:
            return i + 1  # Return 1-indexed position
    return -1

def binary_search_score(scores, target_score):
    """
    Perform binary search to find a score in the sorted list.
    
    Args:
        scores: Sorted list of test scores
        target_score: The score to search for
    
    Returns:
        Position (1-indexed) if found, -1 if not found
    """
    left = 0
    right = len(scores) - 1
    
    while left <= right:
        mid = (left + right) // 2
        
        if scores[mid] == target_score:
            return mid + 1  # Return 1-indexed position
        elif scores[mid] < target_score:
            left = mid + 1
        else:
            right = mid - 1
    
    return -1

def display_menu():
    """Display the main menu options."""
    print("\n" + "="*50)
    print("          SEARCHING ALGORITHMS PROGRAM")
    print("="*50)
    print("1. Linear Search - Find a Student ID")
    print("2. Binary Search - Find a Score")
    print("3. Exit")
    print("="*50)

def main():
    # Hardcoded data as required
    student_ids = [1001, 1002, 1003, 1004, 1005, 1006, 1007, 1008, 1009, 1010,
                   1011, 1012, 1013, 1014, 1015, 1016, 1017, 1018, 1019, 1020]
    
    scores = [65, 68, 72, 75, 78, 80, 82, 85, 88, 90, 
              92, 95, 96, 98, 99, 100, 102, 105, 108, 110]
    
    print("Welcome to the Searching Algorithms Program!")
    print(f"Available Student IDs: {student_ids}")
    print(f"Available Scores (sorted): {scores}")
    
    while True:
        display_menu()
        
        try:
            choice = int(input("\nEnter your choice (1-3): "))
            
            if choice == 1:
                # Linear Search - Student ID
                print("\n--- Linear Search: Find Student ID ---")
                print(f"Available Student IDs: {student_ids}")
                
                try:
                    target_id = int(input("Enter the Student ID to search for: "))
                    position = linear_search_student_id(student_ids, target_id)
                    
                    if position != -1:
                        print(f"✓ Student ID {target_id} found at position {position}")
                    else:
                        print(f"✗ Student ID {target_id} not found in the list")
                        
                except ValueError:
                    print("Error: Please enter a valid integer for Student ID")
                    
            elif choice == 2:
                # Binary Search - Score
                print("\n--- Binary Search: Find Score ---")
                print(f"Available Scores (sorted): {scores}")
                
                try:
                    target_score = int(input("Enter the Score to search for: "))
                    position = binary_search_score(scores, target_score)
                    
                    if position != -1:
                        print(f"✓ Score {target_score} found at position {position}")
                    else:
                        print(f"✗ Score {target_score} not found in the list")
                        
                except ValueError:
                    print("Error: Please enter a valid integer for Score")
                    
            elif choice == 3:
                print("\nThank you for using the Searching Algorithms Program!")
                print("Goodbye!")
                break
                
            else:
                print("Invalid choice! Please enter a number between 1 and 3.")
                
            # Ask if user wants to continue (unless they chose to exit)
            if choice != 3:
                continue_choice = input("\nWould you like to perform another search? (y/n): ").lower()
                if continue_choice not in ['y', 'yes']:
                    print("\nThank you for using the Searching Algorithms Program!")
                    print("Goodbye!")
                    break
                    
        except ValueError:
            print("Error: Please enter a valid number (1-3)")

# Additional demonstration functions to show the algorithm steps
def demonstrate_linear_search():
    """Demonstrate linear search with step-by-step output"""
    student_ids = [1001, 1002, 1003, 1004, 1005]
    target = 1003
    
    print("\nDemonstrating Linear Search:")
    print(f"Searching for {target} in {student_ids}")
    
    for i, student_id in enumerate(student_ids):
        print(f"Step {i+1}: Checking position {i+1} - Value: {student_id}")
        if student_id == target:
            print(f"✓ Found at position {i+1}!")
            return i + 1
        else:
            print("  Not a match, continuing...")
    
    print("✗ Target not found")
    return -1

def demonstrate_binary_search():
    """Demonstrate binary search with step-by-step output"""
    scores = [65, 72, 78, 85, 90, 95, 100]
    target = 85
    
    print("\nDemonstrating Binary Search:")
    print(f"Searching for {target} in {scores}")
    
    left = 0
    right = len(scores) - 1
    step = 1
    
    while left <= right:
        mid = (left + right) // 2
        print(f"Step {step}: Left={left+1}, Right={right+1}, Mid={mid+1} (Value: {scores[mid]})")
        
        if scores[mid] == target:
            print(f"✓ Found at position {mid+1}!")
            return mid + 1
        elif scores[mid] < target:
            print(f"  {scores[mid]} < {target}, searching right half")
            left = mid + 1
        else:
            print(f"  {scores[mid]} > {target}, searching left half")
            right = mid - 1
        
        step += 1
    
    print("✗ Target not found")
    return -1

if __name__ == "__main__":
    
    
    main()