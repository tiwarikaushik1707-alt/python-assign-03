from library_manager.inventory import LibraryInventory

def menu():
    print("\n--- Library Inventory Manager ---")
    print("1. Add Book")
    print("2. Issue Book")
    print("3. Return Book")
    print("4. View All Books")
    print("5. Search Book")
    print("6. Exit")

def main():
    inventory = LibraryInventory()

    while True:
        menu()
        choice = input("Enter your choice (1-6): ")

        if choice == "1":
            title = input("Enter book title: ")
            author = input("Enter author name: ")
            isbn = input("Enter ISBN: ")
            inventory.add_book(title, author, isbn)

        elif choice == "2":
            isbn = input("Enter ISBN to issue: ")
            inventory.issue_book(isbn)

        elif choice == "3":
            isbn = input("Enter ISBN to return: ")
            inventory.return_book(isbn)

        elif choice == "4":
            inventory.display_all()

        elif choice == "5":
            title = input("Enter title to search: ")
            results = inventory.search_by_title(title)
            if results:
                for book in results:
                    print(book)
            else:
                print("No matching books found.")

        elif choice == "6":
            print("Exiting program...")
            break

        else:
            print("Invalid choice. Please try again.")

if __name__ == "__main__":
    main()
