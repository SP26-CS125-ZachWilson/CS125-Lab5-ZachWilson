from models import Book, Author


def menu():
    Author.create_table()
    Book.create_table()

    while True:
        print("\n--- BOOK MANAGER ---")
        print("1. Add Author\n2. Add Book\n3. View All\n4. Exit")
        choice = input("Select an option: ")

        if choice == '1':
            name = input("Author Name: ")
            Author(name, 1980, "USA").save()
            print("Author saved!")

        elif choice == '2':
            try:
                title = input("Book Title: ")
                # Simplified: assuming author ID 1 for speed of demo
                print("Tip: Ensure an Author exists first (ID 1)")
                isbn = input("ISBN (10 or 13 digits): ")
                year = input("Year: ")

                new_book = Book(title, 1, isbn, year)
                new_book.save()
                print("Book added successfully!")
            except ValueError as e:
                print(f"Validation Error: {e}")

        elif choice == '3':
            print("\nID | Title | Author | ISBN | Year")
            for b in Book.find_all():
                print(f"{b[0]} | {b[1]} | {b[2]} | {b[3]} | {b[4]}")

        elif choice == '4':
            break


if __name__ == "__main__":
    menu()