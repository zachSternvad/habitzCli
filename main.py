import os

class Colors:
    GREEN = "\033[92m"
    RESET = "\033[0m"

COMPLETED_FILE = "completed_items.txt"
UNCOMPLETED_FILE = "items.txt"

# Greeting and main function
def main():
    print("---Daily Habits---")  
    print("\n--Select a section--")
    print("1. List all tasks for the day")
    print("2. List Morning tasks")
    print("3. List Evening tasks")
    print("4. List all completed tasks")
    print("5. List uncompleted tasks")
    
    print("\n6. Add task")
    print("7. Remove task")
    
    print("\n0. EXIT")
    
# User input
    user_input = input("Enter a number: ")
    number = int(user_input)
    
# List all tasks
    if number == 1:
        print("all tasks")
        
# List Morning tasks
    elif number == 2:
        print("morning tasks")
    
# List Evening tasks
    elif number == 3:
        print("evening task")

# List completed tasks
    elif number == 4:
        print("completed task")

# List uncompleted tasks
    elif number == 5:
        print("uncompleted task!")

# Add task
    elif number == 6:
        print("add new task")

# Remove task
    elif number == 7:
        print("remove existing task")

# Exit app
    elif number == 0:
        exit()
        
# Error handling
    else:
        print("INVALID input please try again!")

main()