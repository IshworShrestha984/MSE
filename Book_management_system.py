
# Book Management System

books = {}

while True:
    print("\n===== BOOK MANAGEMENT SYSTEM =====")
    print("1. Add Book")
    print("2. View Books")
    print("3. Search Book")
    print("4. Remove Book")
    print("5. Exit")

    choice = input("Enter your choice: ").strip()

    # Add a book
    if choice == "1":
        title = input("Enter book title: ").strip()
        author = input("Enter author name: ").strip()

        if not title or not author:
            print("Title and author cannot be empty.")

        elif title.lower() in books:
            print("Book already exists.")

        else:
            books[title.lower()] = {
                "title": title,
                "author": author
            }

            print("Book added successfully.")

    # View all books
    elif choice == "2":
        if not books:
            print("No books available.")

        else:
            print("\n===== BOOK LIST =====")

            for book in books.values():
                print(f"Title: {book['title']}")
                print(f"Author: {book['author']}")
                print("--------------------")

    # Search for a book
    elif choice == "3":
        title = input("Enter book title to search: ").strip()

        if title.lower() in books:
            book = books[title.lower()]

            print("\nBook found!")
            print(f"Title: {book['title']}")
            print(f"Author: {book['author']}")

        else:
            print("Book not found.")

    # Remove a book
    elif choice == "4":
        title = input("Enter book title to remove: ").strip()

        if title.lower() in books:
            del books[title.lower()]

            print("Book removed successfully.")

        else:
            print("Book not found.")

    # Exit the program
    elif choice == "5":
        print("Thank you for using Book Management System.")
        break

    # Invalid choice
    else:
        print("Invalid choice. Please try again.")
