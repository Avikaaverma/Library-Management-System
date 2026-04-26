from utils import books

def show():
    if len(books) == 0:
        print("The library is empty.")
    else:
        print("\n--- Current Books ---")
        for b in books:
            print("-", b)