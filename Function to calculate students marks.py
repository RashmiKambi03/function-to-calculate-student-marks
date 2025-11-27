# Function to calculate total
def calculate_total(marks):
    return sum(marks)

# Function to calculate percentage
def calculate_percentage(total, subjects):
    return total / subjects

# Function to calculate grade
def calculate_grade(percentage):
    if percentage >= 90:
        return "A+"
    elif percentage >= 80:
        return "A"
    elif percentage >= 70:
        return "B"
    elif percentage >= 60:
        return "C"
    elif percentage >= 50:
        return "D"
    else:
        return "Fail"

# Function to display result
def display_result(name, total, percentage, grade):
    print("\n--- Student Report Card ---")
    print(f"Name: {name}")
    print(f"Total Marks: {total}")
    print(f"Percentage: {percentage:.2f}%")
    print(f"Grade: {grade}")

# Main function
def main():
    name = input("Enter student name: ")
    
    print("Enter marks of 5 subjects:")
    marks = []
    for i in range(1, 6):
        mark = int(input(f"Subject {i}: "))
        marks.append(mark)

    total = calculate_total(marks)
    percentage = calculate_percentage(total, 5)
    grade = calculate_grade(percentage)

    display_result(name, total, percentage, grade)

# Calling the main function
main()
