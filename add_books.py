from utils import books

def add():
    name = input("Enter the name of the book to add: ").strip().upper()
    
    if name in books:
        print("This book is already in the library.")
    else:
        books.append(name)
        print("Book added successfully!")