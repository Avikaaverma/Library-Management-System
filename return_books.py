from utils import books, issue_book

def return_book():
    name = input("Enter book name to return: ").strip().upper()
    
    if name in issue_book:
        issue_book.remove(name)
        books.append(name)
        print("Thank you! Book returned.")
    else:
        print("Error: This book wasn't issued.")