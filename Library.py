class Library:
    book_list = []

    @classmethod
    def entry_book(cls, book):
        cls.book_list.append(book)

    @classmethod
    def all_books_info(cls):
        if not cls.book_list:
            print("No books available in the library.")
        else:
            for book in cls.book_list:
                print(book.view_book_info())

    @classmethod
    def find_book_by_id(cls, book_id):
        for book in cls.book_list:
            if book.get_book_id() == book_id:
                return book
        return None


class Book:
    def __init__(self, book_id, title, author, availability=True):
        self.__book_id = book_id
        self.__title = title
        self.__author = author
        self._availability = availability

        Library.entry_book(self)

    def get_book_id(self):
        return self.__book_id

    def borrow_book(self):
        if self._availability:
            self._availability = False
            return f"You borrowed '{self.__title}'."
        return f"'{self.__title}' is not available."

    def return_book(self):
        if not self._availability:
            self._availability = True
            return f"You returned '{self.__title}'."
        return f"'{self.__title}' was already available."

    def view_book_info(self):
        status = "Available" if self._availability else "Unavailable"
        return f"{self.__book_id} | {self.__title} | {self.__author} | {status}"


def get_book_id(message):
    try:
        book_id = int(input(message))
        return book_id
    except ValueError:
        print("Invalid input. Please enter a number for the book ID.")
        return None


def main_menu():
    Book(1, "The Great Gatsby", "F. Scott Fitzgerald")
    Book(2, "Harry Potter", "J.K. Rowling")
    Book(3, "Atomic Habits", "James Clear")

    while True:
        print("\nWelcome to the Library Menu!")
        print("1. View All Books")
        print("2. Borrow Book")
        print("3. Return Book")
        print("4. Exit")

        choice = input("Enter your choice: ")

        if choice == "1":
            Library.all_books_info()

        elif choice == "2":
            book_id = get_book_id("Enter book ID to borrow: ")

            if book_id is None:
                continue

            book = Library.find_book_by_id(book_id)

            if book:
                print(book.borrow_book())
            else:
                print("Invalid book ID. Book not found.")

        elif choice == "3":
            book_id = get_book_id("Enter book ID to return: ")

            if book_id is None:
                continue

            book = Library.find_book_by_id(book_id)

            if book:
                print(book.return_book())
            else:
                print("Invalid book ID. Book not found.")

        elif choice == "4":
            print("Goodbye!")
            break

        else:
            print("Invalid choice. Please try again.")


if __name__ == "__main__":
    main_menu()