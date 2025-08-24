'''
Write a program to input n numbers and store them in a list. Then perform the following
operations: i) Using built in functions ii) without using built-in functions:
a. Find the maximum and minimum number
b. Sort the list in ascending order
c. Remove duplicate elements
'''
def get_user_list(n):
    numbers = []
    print(f"Please enter {n} integers, one at a time:")
    for i in range(n):
        while True:
            try:
                num = int(input(f"Enter number #{i+1}: "))
                numbers.append(num)
                break
            except ValueError:
                print("Invalid input. Please enter a valid integer.")
    return numbers

def perform_operations(numbers):
    print("\n--- Original List ---")
    print(numbers)

    print("\n--- a. Finding Max and Min ---")
    
    print("\ni) Using built-in functions:")
    print(f"Maximum number: {max(numbers)}")
    print(f"Minimum number: {min(numbers)}")

    print("\nii) Without using built-in functions:")
    if not numbers:
        print("List is empty, cannot find max and min.")
    else:
        my_max = numbers[0]
        my_min = numbers[0]

        for num in numbers[1:]:
            if num > my_max:
                my_max = num
            if num < my_min:
                my_min = num
        print(f"Maximum number: {my_max}")
        print(f"Minimum number: {my_min}")

    print("\n\n--- b. Sorting the List ---")
    print("\ni) Using built-in functions:")
    sorted_list_builtin = sorted(numbers)
    print(f"Sorted list: {sorted_list_builtin}")
    print("\nii) Without using built-in functions (Bubble Sort):")
    my_sorted_list = numbers[:]  # Create a copy to work on
    n = len(my_sorted_list)
    for i in range(n):
        for j in range(0, n - i - 1):
            if my_sorted_list[j] > my_sorted_list[j + 1]:
                my_sorted_list[j], my_sorted_list[j + 1] = my_sorted_list[j + 1], my_sorted_list[j]
    print(f"Sorted list: {my_sorted_list}")
    print("\n\n--- c. Removing Duplicates ---")
    print("\ni) Using built-in functions (sets):")
    unique_list_builtin = list(set(numbers))
    print(f"List without duplicates: {unique_list_builtin}")
    print("\nii) Without using built-in functions:")
    unique_list_manual = []
    for item in numbers:
        if item not in unique_list_manual:
            unique_list_manual.append(item)
    print(f"List without duplicates: {unique_list_manual}")


#Given two lists of integers, write a program to merge them into a single list and then remove the elements that are common in both.
def get_lists(prompt):
    while True:
        try:
            user_input = input(prompt)
            numbers = [int(num) for num in user_input.split()]
            return numbers
        except ValueError:
            print("Invalid input. Please enter numbers separated by spaces.")

def merge_and_filter_lists():
    print("Welcome to the List Merger and Filterer!")
    
    list1 = get_lists("Enter the first list of numbers, separated by spaces: ")
    list2 = get_lists("Enter the second list of numbers, separated by spaces: ")

    print(f"\nYour first list: {list1}")
    print(f"Your second list: {list2}")
    set1 = set(list1)
    set2 = set(list2)
    common_elements = set1.intersection(set2)
    merged_list = list1 + list2
    final_list = []
    for element in merged_list:
        if element not in common_elements:
            final_list.append(element)
    
    print("\n--- Results ---")
    print(f"Common elements: {list(common_elements)}")
    print(f"Final merged list with common elements removed: {final_list}")
    print("---------------")


#Create a program that reads a sentence from the user and stores each word as an element of a list. Then count the frequency of each word using only lists.
def count_word_frequency():
    sentence = input("Enter a sentence: ").lower()
    words = sentence.split()
    if not words:
        print("The sentence is empty.")
        return
    unique_words = []
    word_counts = []
    for word in words:
        if word in unique_words:
            index = unique_words.index(word)
            word_counts[index] += 1
        else:
            unique_words.append(word)
            word_counts.append(1)

    print("\n--- Word Frequency ---")
    for i in range(len(unique_words)):
        print(f"'{unique_words[i]}': {word_counts[i]}")


#Write a program to simulate a basic stack and queue using a list. Provide options to push, pop (stack), enqueue, and dequeue (queue).
def simulate_data_structures():
    stack = []
    queue = []
    while True:
        print("\n--- Data Structure Simulation ---")
        print("1. Stack Operations")
        print("2. Queue Operations")
        print("3. Exit")
        choice = input("Enter your choice (1/2/3): ")
        if choice == '1':
            while True:
                print("\n--- Stack Menu ---")
                print("1. Push (add element)")
                print("2. Pop (remove element)")
                print("3. Back to main menu")
                stack_choice = input("Enter your choice (1/2/3): ")
                if stack_choice == '1':
                    try:
                        element = input("Enter element to push onto the stack: ")
                        stack.append(element)
                        print(f"Pushed '{element}'. Current stack: {stack}")
                    except ValueError:
                        print("Invalid input.")
                elif stack_choice == '2':
                    if stack:
                        popped_element = stack.pop()
                        print(f"Popped '{popped_element}'. Current stack: {stack}")
                    else:
                        print("Stack is empty.")
                elif stack_choice == '3':
                    break
                else:
                    print("Invalid choice. Please choose from the options.")        
        elif choice == '2':
            while True:
                print("\n--- Queue Menu ---")
                print("1. Enqueue (add element)")
                print("2. Dequeue (remove element)")
                print("3. Back to main menu")
                queue_choice = input("Enter your choice (1/2/3): ")
                if queue_choice == '1':
                    element = input("Enter element to enqueue to the queue: ")
                    queue.append(element)
                    print(f"Enqueued '{element}'. Current queue: {queue}")
                elif queue_choice == '2':
                    if queue:
                        dequeued_element = queue.pop(0)
                        print(f"Dequeued '{dequeued_element}'. Current queue: {queue}")
                    else:
                        print("Queue is empty.")
                elif queue_choice == '3':
                    break
                else:
                    print("Invalid choice. Please choose from the options.")
        
        elif choice == '3':
            print("Exiting the program. Goodbye!")
            break
        
        else:
            print("Invalid choice. Please choose from the options.")


#Write a Python function that accepts a list and returns a new list containing only the elements at even indexes and those that are prime numbers.
import math

def is_prime(n):
    if n <= 1:
        return False
    for i in range(2, int(math.sqrt(n)) + 1):
        if n % i == 0:
            return False
    return True

def filter_list_by_criteria():
    print("This program filters a list based on two criteria: ")
    print("- The element\'s index is even.")
    print("- The element itself is a prime number.")
    
    sample_list = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20]
    
    print("\nOriginal list:")
    print(sample_list)
    filtered_list = []
    
    for index, element in enumerate(sample_list):
        if index % 2 == 0 or is_prime(element):
            filtered_list.append(element)
       
    print("\nFiltered list:")
    print(filtered_list)


'''
Write a program to create a tuple of n numbers, then find:
a. The average of the numbers
b. The median
c. The mode (without using libraries)
'''
def get_user_numbers_as_tuple():
    while True:
        try:
            n = int(input("Enter the number of elements for your tuple: "))
            if n <= 0:
                print("Please enter a positive number.")
                continue
            user_input = input(f"Enter {n} numbers, separated by spaces: ")
            numbers_list = [float(num) for num in user_input.split()]
            if len(numbers_list) != n:
                print(f"You entered {len(numbers_list)} numbers, but you specified {n}. Please try again.")
                continue            
            return tuple(numbers_list)
        except ValueError:
            print("Invalid input. Please enter valid numbers separated by spaces.")

def calculate_stats(numbers_tuple):
    if not numbers_tuple:
        print("The tuple is empty. Cannot calculate statistics.")
        return
    print(f"\nYour tuple of numbers: {numbers_tuple}")
    print("\n--- a. Calculating the Average ---")
    total_sum = 0
    for num in numbers_tuple:
        total_sum += num
    average = total_sum / len(numbers_tuple)
    print(f"The average is: {average}")

    print("\n--- b. Calculating the Median ---")
    sorted_numbers = sorted(list(numbers_tuple))
    n = len(sorted_numbers)    
    if n % 2 == 1:
        median = sorted_numbers[n // 2]
    else:
        middle1 = sorted_numbers[n // 2 - 1]
        middle2 = sorted_numbers[n // 2]
        median = (middle1 + middle2) / 2
    print(f"The median is: {median}")
    
    print("\n--- c. Calculating the Mode ---")
    if not numbers_tuple:
        print("Cannot find mode of an empty tuple.")
        return
    counts = []
    for num in numbers_tuple:
        found = False
        for item in counts:
            if item[0] == num:
                item[1] += 1
                found = True
                break
        if not found:
            counts.append([num, 1])    
    if not counts:
        print("No mode found (tuple is empty).")
        return
    max_count = 0
    for item in counts:
        if item[1] > max_count:
            max_count = item[1]
    if max_count == 1:
        print("There is no unique mode (all elements appear once).")
    else:
        modes = [item[0] for item in counts if item[1] == max_count]
        print(f"The mode(s) is/are: {modes}")


#Write a program that receives a list of tuples representing (x, y) coordinates. Determine whether the points form a straight line.
def are_points_on_a_line(coordinates):
    if len(coordinates) <= 2:
        return True
    x1, y1 = coordinates[0]
    x2, y2 = coordinates[1]
    if x1 == x2:
        for i in range(2, len(coordinates)):
            if coordinates[i][0] != x1:
                return False
        return True
    initial_slope = (y2 - y1) / (x2 - x1)
    for i in range(2, len(coordinates)):
        x_prev, y_prev = coordinates[i-1]
        x_curr, y_curr = coordinates[i]
        if x_curr - x_prev == 0:
            return False
        
        current_slope = (y_curr - y_prev) / (x_curr - x_prev)
        if abs(current_slope - initial_slope) > 1e-9:
            return False
    return True

def test_Cases():
    print("------Points on a straight line-------")
    line_points = [(1, 1), (2, 2), (3, 3), (4, 4)]
    print(f"Points: {line_points}")
    print(f"Do they form a straight line? {are_points_on_a_line(line_points)}")
    print("-" * 20)

    print("------Points not on a straight line-------")
    not_line_points = [(1, 1), (2, 3), (3, 2)]
    print(f"Points: {not_line_points}")
    print(f"Do they form a straight line? {are_points_on_a_line(not_line_points)}")
    print("-" * 20)

    print("------Vertical line-------")
    vertical_line_points = [(5, 1), (5, 5), (5, 9)]
    print(f"Points: {vertical_line_points}")
    print(f"Do they form a straight line? {are_points_on_a_line(vertical_line_points)}")
    print("-" * 20)
    
    print("------Edge case with two points-------")
    two_points = [(0, 0), (1, 1)]
    print(f"Points: {two_points}")
    print(f"Do they form a straight line? {are_points_on_a_line(two_points)}")


#Write a program to input two sets of student roll numbers: one who play cricket and another who play football. Find:
def analyze_sports_teams():
    print("--- Sports Team Analysis Program ---")
    try:
        cricket_input = input("Enter roll numbers of students who play cricket (separated by spaces): ")
        cricket_rolls = set(cricket_input.split())
    except Exception:
        print("Invalid input for cricket team. Please enter numbers separated by spaces.")
        return
    try:
        football_input = input("Enter roll numbers of students who play football (separated by spaces): ")
        football_rolls = set(football_input.split())
    except Exception:
        print("Invalid input for football team. Please enter numbers separated by spaces.")
        return
    try:
        master_input = input("Enter all student roll numbers in the class (separated by spaces): ")
        master_list = set(master_input.split())
    except Exception:
        print("Invalid input for master list. Please enter numbers separated by spaces.")
        return

    both_sports = cricket_rolls.intersection(football_rolls)
    only_one_sport = cricket_rolls.symmetric_difference(football_rolls)
    all_players = cricket_rolls.union(football_rolls)
    neither_sport = master_list.difference(all_players)

    print("\n--- Analysis Results ---")

    print(f"1. Roll numbers of students who play both cricket and football:")
    print(list(both_sports))
    print(f"\n2. Roll numbers of students who play only one sport:")
    print(list(only_one_sport))
    print(f"\n3. Roll numbers of students who play neither sport:")
    print(list(neither_sport))
    print("-------------------------")

#Create a set of random numbers. Add more numbers until the set has 10 unique elements. Also, remove the smallest and largest element
import random

def get_random_unique_numbers(target_size):
    random_set = set()
    while len(random_set) < target_size:
        random_number = random.randint(1, 100)
        random_set.add(random_number)        
    return random_set

def remove_min_max_from_set():
    TARGET_SIZE = 10
    print(f"Generating a set of {TARGET_SIZE} unique random numbers...")
    random_numbers_set = get_random_unique_numbers(TARGET_SIZE)
    print("\nOriginal set:")
    print(random_numbers_set)
    print(f"Original set (sorted for easy viewing): {sorted(list(random_numbers_set))}")

    print("\nRemoving the smallest and largest elements...")

    if len(random_numbers_set) < 2:
        print("Cannot remove smallest and largest elements from a set with less than two items.")
    smallest = min(random_numbers_set)
    largest = max(random_numbers_set)
    random_numbers_set.remove(smallest)
    random_numbers_set.remove(largest)
    
    print(f"\nFinal set after removing min and max:")
    print(random_numbers_set)
    print(f"Final set (sorted for easy viewing): {sorted(list(random_numbers_set))}")


#Write a Python function that accepts a sentence and returns a set of all unique vowels used.
def find_unique_vowels():
    vowels = {'a', 'e', 'i', 'o', 'u'}
    print("This program finds all unique vowels in a sentence.")
    user_sentence = input("Enter a sentence: ")    
    found_vowels = set()
    for char in user_sentence:
        char_lower = char.lower()
        if char_lower in vowels:
            found_vowels.add(char_lower)    
    print("\n--- Results ---")
    print(f"The sentence you entered is: '{user_sentence}'")
    print(f"The unique vowels found are: {found_vowels}")
    print("----------------")        


#Given a list of numbers with duplicates, use a set to remove the duplicates. Then, convert it back to a sorted list and display the result.
def remove_duplicates_and_sort():
    print("This program removes duplicates from a list and sorts it.")    
    sample_list = [5, 2, 8, 2, 5, 9, 1, 8, 3, 4]
    print("\nOriginal list with duplicates:")
    print(sample_list)
    unique_numbers_set = set(sample_list)
    sorted_unique_list = sorted(list(unique_numbers_set))  
    print("\nResulting list (unique and sorted):")
    print(sorted_unique_list)  


'''
Create a dictionary to store student names as keys and their scores in three subjects as
values (in a list). Write functions to:
a. Display the average marks of each student
b. Find the topper
c. Update the marks of a student
'''
def student_score_tracker():
    student_data = {
        'Alice': [85, 92, 78],
        'Bob': [90, 88, 95],
        'Charlie': [75, 80, 82]
    }
    def display_averages(data):
        print("\n--- Student Averages ---")
        if not data:
            print("No student data available.")
            return

        for name, scores in data.items():
            if scores:
                average = sum(scores) / len(scores)
                print(f"{name}'s average score: {average:.2f}")
            else:
                print(f"{name} has no scores.")
    def find_topper(data):
        print("\n--- Finding the Topper ---")
        if not data:
            print("No student data available.")
            return
        topper = None
        highest_average = -1
        for name, scores in data.items():
            if scores:
                average = sum(scores) / len(scores)
                if average > highest_average:
                    highest_average = average
                    topper = name
        if topper:
            print(f"The topper is {topper} with an average score of {highest_average:.2f}.")
        else:
            print("Unable to determine the topper.")

    def update_student_marks(data):
        print("\n--- Update Student Marks ---")
        name_to_update = input("Enter the name of the student to update: ")
        
        if name_to_update in data:
            try:
                new_marks_str = input(f"Enter {name_to_update}'s new marks (e.g., 88 90 92): ")
                new_marks = [float(score) for score in new_marks_str.split()]
                data[name_to_update] = new_marks
                print(f"Successfully updated {name_to_update}'s marks.")
            except ValueError:
                print("Invalid marks entered. Please use numbers separated by spaces.")
        else:
            print(f"Student '{name_to_update}' not found.")

    while True:
        print("\n\n--- Main Menu ---")
        print("1. Display all student averages")
        print("2. Find the topper")
        print("3. Update student marks")
        print("4. Exit")        
        choice = input("Enter your choice (1/2/3/4): ")
        if choice == '1':
            display_averages(student_data)
        elif choice == '2':
            find_topper(student_data)
        elif choice == '3':
            update_student_marks(student_data)
        elif choice == '4':
            print("Exiting program. Goodbye!")
            break
        else:
            print("Invalid choice. Please enter a number from 1 to 4.")


#Write a program that reads a text and counts the frequency of each character (excluding spaces and special characters) using a dictionary.
def count_character_frequency():
    text = input("Enter a sentence or phrase: ").lower()
    ignore_chars = " !@#$%^&*()_+-=[]{}|;':\",.<>/?`~"
    char_counts = {}
    for char in text:
        if char not in ignore_chars:
            if char in char_counts:
                char_counts[char] += 1
            else:
                char_counts[char] = 1
    print("\n--- Character Frequencies ---")
    if not char_counts:
        print("No characters to count. Please enter a valid text.")
        return
    for char in sorted(char_counts.keys()):
        print(f"'{char}': {char_counts[char]}")    
    print("-----------------------------")


'''
Build a dictionary where the keys are product names and the values are their prices.
Implement options to:
a. Add a new product
b. Update price of an existing product
c. Find products within a given price range
'''
def product_management():
    products = {}
    def add_product():
        print("\n--- Add a New Product ---")
        try:
            name = input("Enter product name: ").strip()
            if not name:
                print("Product name cannot be empty.")
                return
            price = float(input(f"Enter price for '{name}': "))
            if price < 0:
                print("Price cannot be negative.")
                return
            if name in products:
                print(f"Warning: Product '{name}' already exists. Use 'Update' to change its price.")
            else:
                products[name] = price
                print(f"Product '{name}' added with price Rs.{price:.2f}.")
        except ValueError:
            print("Invalid price. Please enter a valid number.")
    
    def update_product_price():
        print("\n--- Update Product Price ---")
        try:
            name = input("Enter the name of the product to update: ").strip()
            if not name:
                print("Product name cannot be empty.")
                return
            if name in products:
                new_price = float(input(f"Enter the new price for '{name}': "))
                if new_price < 0:
                    print("Price cannot be negative.")
                    return
                products[name] = new_price
                print(f"Price for '{name}' updated to Rs.{new_price:.2f}.")
            else:
                print(f"Product '{name}' not found.")
        except ValueError:
            print("Invalid price. Please enter a valid number.")

    def find_products_in_range():
        print("\n--- Find Products by Price Range ---")
        try:
            min_price = float(input("Enter the minimum price: "))
            max_price = float(input("Enter the maximum price: "))            
            if min_price > max_price:
                print("Minimum price cannot be greater than maximum price.")
                return
            found_products = {}
            for name, price in products.items():
                if min_price <= price <= max_price:
                    found_products[name] = price
            if found_products:
                print(f"\nProducts found in the range Rs.{min_price:.2f} to Rs.{max_price:.2f}:")
                for name, price in found_products.items():
                    print(f"- {name}: Rs.{price:.2f}")
            else:
                print("No products found in the specified price range.")
        except ValueError:
            print("Invalid input. Please enter valid numbers.")

    while True:
        print("\n\n--- Product Management Menu ---")
        print("1. Add a new product")
        print("2. Update product price")
        print("3. Find products in a price range")
        print("4. Exit")        
        choice = input("Enter your choice (1/2/3/4): ")
        if choice == '1':
            add_product()
        elif choice == '2':
            update_product_price()
        elif choice == '3':
            find_products_in_range()
        elif choice == '4':
            print("Exiting program. Goodbye!")
            break
        else:
            print("Invalid choice. Please enter a number from 1 to 4.")


'''
MINI PROJECT: Student Report Card Management System
Problem Statement:
Design and implement a Student Report Card Management System using Python that
allows a teacher to:
    ● Add new student records (name, roll number, subject-wise marks).
    ● View the report of all students.
    ● Display the topper(s) of the class based on average marks.
    ● Search for a student by roll number.
    ● Display all students who have failed in one or more subjects.
    ● Optionally update marks of any student.
'''
import sys
def student_report_card_system():
    student_records = {}
    SUBJECTS = ['Math', 'Science', 'History']
    PASSING_SCORE = 40

    def get_valid_input(prompt, input_type, min_val=None, max_val=None):
        while True:
            try:
                user_input = input(prompt)
                if input_type == 'str':
                    if user_input.strip() == "":
                        print("Input cannot be empty. Please try again.")
                        continue
                    return user_input.strip()
                if input_type == 'int':
                    value = int(user_input)
                    if min_val is not None and value < min_val:
                        print(f"Input must be at least {min_val}. Please try again.")
                        continue
                    if max_val is not None and value > max_val:
                        print(f"Input must be at most {max_val}. Please try again.")
                        continue
                    return value
                if input_type == 'float':
                    value = float(user_input)
                    if min_val is not None and value < min_val:
                        print(f"Input must be at least {min_val}. Please try again.")
                        continue
                    if max_val is not None and value > max_val:
                        print(f"Input must be at most {max_val}. Please try again.")
                        continue
                    return value
            except ValueError:
                print(f"Invalid input. Please enter a valid {input_type}.")

    def add_student():
        print("\n--- Add New Student Record ---")
        name = get_valid_input("Enter student name: ", 'str')
        roll_number = get_valid_input("Enter roll number: ", 'int', min_val=1)
        if roll_number in student_records:
            print(f"Error: A student with roll number {roll_number} already exists.")
            return
        marks = {}
        print("Enter marks for the following subjects (0-100):")
        for subject in SUBJECTS:
            score = get_valid_input(f"Enter marks for {subject}: ", 'float', min_val=0, max_val=100)
            marks[subject] = score
        student_records[roll_number] = {
            'name': name,
            'marks': marks
        }
        print(f"Successfully added {name}'s record.")

    def view_all_reports():
        print("\n--- All Student Report Cards ---")
        if not student_records:
            print("No student records found.")
            return
        for roll_number, data in student_records.items():
            name = data['name']
            marks = data['marks']
            total_marks = sum(marks.values())
            average_marks = total_marks / len(SUBJECTS)
            print(f"\n--- Roll No: {roll_number} | Name: {name} ---")
            for subject, score in marks.items():
                status = "Pass" if score >= PASSING_SCORE else "Fail"
                print(f"{subject.ljust(10)}: {score:.2f} ({status})")
            print("-" * 35)
            print(f"Average Marks: {average_marks:.2f}")

    def find_topper():
        print("\n--- Class Topper(s) ---")
        if not student_records:
            print("No student records found.")
            return
        toppers = []
        highest_average = -1
        for roll_number, data in student_records.items():
            average = sum(data['marks'].values()) / len(SUBJECTS)
            if average > highest_average:
                highest_average = average
                toppers = [{'name': data['name'], 'roll_number': roll_number, 'average': average}]
            elif average == highest_average:
                toppers.append({'name': data['name'], 'roll_number': roll_number, 'average': average})
        if toppers:
            print(f"The topper(s) with an average of {highest_average:.2f} are:")
            for topper in toppers:
                print(f"- {topper['name']} (Roll No: {topper['roll_number']})")
        else:
            print("No topper could be determined.")

    def search_student():
        print("\n--- Search Student by Roll Number ---")
        roll_number = get_valid_input("Enter the roll number to search: ", 'int', min_val=1)
        if roll_number in student_records:
            data = student_records[roll_number]
            name = data['name']
            marks = data['marks']
            average_marks = sum(marks.values()) / len(SUBJECTS)            
            print(f"\n--- Report Card for {name} (Roll No: {roll_number}) ---")
            for subject, score in marks.items():
                print(f"{subject.ljust(10)}: {score:.2f}")
            print("-" * 35)
            print(f"Average Marks: {average_marks:.2f}")
        else:
            print(f"No student found with roll number {roll_number}.")

    def display_failed_students():
        print("\n--- Students Who Failed One or More Subjects ---")
        failed_students = []
        for roll_number, data in student_records.items():
            name = data['name']
            marks = data['marks']
            failed_subjects = [subject for subject, score in marks.items() if score < PASSING_SCORE]
            if failed_subjects:
                failed_students.append({
                    'name': name,
                    'roll_number': roll_number,
                    'failed_subjects': failed_subjects
                })
        if failed_students:
            print("The following students have failed in one or more subjects:")
            for student in failed_students:
                print(f"- {student['name']} (Roll No: {student['roll_number']}) failed in: {', '.join(student['failed_subjects'])}")
        else:
            print("No students have failed any subjects. Congratulations!")
    
    def update_marks():
        print("\n--- Update Student Marks ---")
        roll_number = get_valid_input("Enter the roll number of the student to update: ", 'int', min_val=1)
        if roll_number not in student_records:
            print(f"Student with roll number {roll_number} not found.")
            return
        print(f"Available subjects: {', '.join(SUBJECTS)}")
        subject_to_update = get_valid_input("Enter the subject to update marks for: ", 'str').capitalize()
        if subject_to_update not in student_records[roll_number]['marks']:
            print(f"Invalid subject name. Please choose from {', '.join(SUBJECTS)}.")
            return
        new_score = get_valid_input("Enter the new score (0-100): ", 'float', min_val=0, max_val=100)    
        student_records[roll_number]['marks'][subject_to_update] = new_score
        print(f"Marks for {subject_to_update} updated successfully for {student_records[roll_number]['name']}.")

    while True:
        print("\n\n===== Student Report Card System =====")
        print("1. Add a new student record")
        print("2. View all student reports")
        print("3. Find the topper(s)")
        print("4. Search for a student by roll number")
        print("5. Display students who have failed")
        print("6. Update student marks")
        print("7. Exit")
        print("======================================")
        
        choice = input("Enter your choice (1-7): ")
        
        if choice == '1':
            add_student()
        elif choice == '2':
            view_all_reports()
        elif choice == '3':
            find_topper()
        elif choice == '4':
            search_student()
        elif choice == '5':
            display_failed_students()
        elif choice == '6':
            update_marks()
        elif choice == '7':
            print("Exiting the system. Goodbye!")
            sys.exit()
        else:
            print("Invalid choice. Please enter a number between 1 and 7.")




print("------ Question 1 --------------\n")
try:
    n = int(input("Enter the number of integers you want to input: "))
    if n <= 0:
        print("Please enter a positive number.")
    else:
        user_list = get_user_list(n)
        perform_operations(user_list)
except ValueError:
    print("Invalid input. Please enter a valid integer for the number of elements.")
print("------ Question 2 --------------\n")
merge_and_filter_lists()
print("------ Question 3 --------------\n")
count_word_frequency()
print("------ Question 4 --------------\n")
simulate_data_structures()
print("------ Question 5 --------------\n")
filter_list_by_criteria()
print("------ Question 6 --------------\n")
user_tuple = get_user_numbers_as_tuple()
if user_tuple:
    calculate_stats(user_tuple)
print("------ Question 7 --------------\n")
test_Cases()
print("------ Question 8 --------------\n")
analyze_sports_teams()
print("------ Question 9 --------------\n")
remove_min_max_from_set()
print("------ Question 10 --------------\n")
find_unique_vowels()
print("------ Question 11 --------------\n")
remove_duplicates_and_sort()
print("------ Question 12 --------------\n")
student_score_tracker()
print("------ Question 13 --------------\n")
count_character_frequency()
print("------ Question 14 --------------\n")
product_management()
print("------ Mini Project --------------\n")
student_report_card_system()