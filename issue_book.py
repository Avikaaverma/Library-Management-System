from utils import books, issue_book

def issue():
    name = input("Type the name of the book to issue: ").strip().upper()
    
    if name in books:
        books.remove(name)
        issue_book.append(name)
        print("Book issued! Please return it on time.")
    else:
        print("Sorry, we couldn't find that book name in our list.")