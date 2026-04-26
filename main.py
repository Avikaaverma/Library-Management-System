from add_books import add
from show_books import show
from issue_book import issue
from return_books import return_book

def library():
    while True:
        print("\n=== UNIVERSITY LIBRARY SYSTEM ===")
        print("1. Add Book")
        print("2. Show All Books")
        print("3. Issue Book")
        print("4. Return Book")
        print("5. Exit")
        
        # We removed 'int()' so it won't crash if you type a letter
        choice = input("Enter your choice (1-5): ")
        
        if choice == "1":
            add()
        elif choice == "2":
            show()
        elif choice == "3":
            issue()
        elif choice == "4":
            return_book()
        elif choice == "5":
            print("System Closed. Goodbye!")
            break
        else:
            print("Invalid choice! Please enter a number between 1 and 5.")

if __name__ == "__main__":
    library()