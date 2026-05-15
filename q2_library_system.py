# Library Book Management System

catalog = {}
borrowed_books = []
members = set()


# Add Book
def add_book(catalog, book_id, title, author, year):
    catalog[book_id] = (title, author, year)
    print("Book added successfully!")


# Borrow Book
def borrow_book(catalog, borrowed_books, book_id):
    if book_id in catalog and book_id not in borrowed_books:
        borrowed_books.append(book_id)
        print("Book borrowed successfully.")
    elif book_id in borrowed_books:
        print("Book already borrowed.")
    else:
        print("Book not found.")


# Return Book
def return_book(borrowed_books, book_id):
    if book_id in borrowed_books:
        borrowed_books.remove(book_id)
        print("Book returned successfully.")
    else:
        print("Book was not borrowed.")


# Register Member
def register_member(members, member_id):
    if member_id in members:
        print("Duplicate member ignored.")
    else:
        members.add(member_id)
        print("Member registered.")


# Show Available Books
def show_available(catalog, borrowed_books):
    print("\nAvailable Books:")

    for book_id, details in catalog.items():
        if book_id not in borrowed_books:
            title, author, year = details
            print(f"{book_id} -> {title} | {author} | {year}")


# Runtime Input
n = int(input("Enter number of books: "))

for i in range(n):
    print(f"\nEnter details for Book {i+1}")
    book_id = int(input("Book ID: "))
    title = input("Title: ")
    author = input("Author: ")
    year = int(input("Year: "))

    add_book(catalog, book_id, title, author, year)


m = int(input("\nEnter number of members: "))

for i in range(m):
    member_id = int(input(f"Enter Member ID {i+1}: "))
    register_member(members, member_id)


b = int(input("\nHow many books to borrow? "))

for i in range(b):
    book_id = int(input("Enter Book ID to borrow: "))
    borrow_book(catalog, borrowed_books, book_id)


r = int(input("\nHow many books to return? "))

for i in range(r):
    book_id = int(input("Enter Book ID to return: "))
    return_book(borrowed_books, book_id)


show_available(catalog, borrowed_books)

print("\nMembers:", members)
print("Borrowed Books:", borrowed_books)