class Book:
    def __init__(self,book_id,title,author,availability):
        # Initialize book details
        self.book_id = book_id
        self.title = title
        self.author = author
        self.availability = availability
        self.total_copies = availability
        
    # Method to view book details    
    def view_books(self):
        return f"Book ID: {self.book_id}, Title: {self.title}, Author: {self.author}, Available Copies: {self.availability}"

    # Method to borrow books
    def borrow_book(self,num_copies):
        
        # Check if enough books are available
        if num_copies <= self.availability:
            self.availability -= num_copies
            return f"Borrowed {num_copies} copies. Balance copies of '{self.title}': {self.availability}."
        else:
            return f"Not enough Books. Only {self.availability} copies left."
    
    
    # Method to return book details    
    def return_book(self,num_copies):
        
        # check if return exceeds total_copies
        if self.availability + num_copies > self.total_copies:
            return f"Cannot return {num_copies} copies. It exceeds the total copies of '{self.title}'."
        self.availability += num_copies
        return f"Returned {num_copies} copies. Balance copies of '{self.title}': {self.availability}."

# Book objects created book_id, title, author, availability
books = [
        Book(1,"Hidden potential","Adam Grand",5),
        Book(2,"Harry Potter Series","J.K. Rowling",3),
        Book(3,"The God of Small Things","Arundhati Roy",4),
        Book(4,"The Alchemist","Paulo Coelho",2),
        Book(5,"The Great Gatsby","F. Scott Fitzgerald",6)
    ]


# Function to find a book by its book_id
def find_book_by_id(book_id):
    for book in books:
        if book.book_id == book_id:
            return book
    return None

# Main loop
while True:
    
    # Display menu and get user choice
    try:
        choice = int(input("\n Library Management : \n1.View Books \n2. Borrowed Book \n3. Return Book \n4. Exit \n5. Add New Book \n6. Remove Book \n Enter your choice (1-4):\n"))
    except ValueError:
        print("Invalid choice. Please enter a correct option (1-6).\n")
        continue
    
    # View books
    if choice == 1:
        print('\n Available Books')
        for book in books:
            print(book.view_books())
            
    
    # Borrow Books
    elif choice == 2:
        try:
            book_id = int(input("Enter Book ID to borrow: "))
        except ValueError:
            print("Invalid input. Please enter a numeric value for Book ID.\n")
            continue
        
        book = find_book_by_id(book_id)
        
        # check if book found
        if not book:
            print(f"Book with ID {book_id} not found.\n")
            continue  
            
        try:
            num_copies = int(input("Enter number of copies to borrow: "))
        except ValueError:
            print("Invalid input. Please enter numeric values for number of copies.\n")
            continue       
        
        # Validation in num_copies
        if num_copies <= 0:
            print("Number of Books must be greater than zero.")
            continue        
        
        print("\n Borrow Book")
        print(book.borrow_book(num_copies))
            
    
    # Return Books
    elif choice == 3:
        try:
            book_id = int(input("Enter Book ID to return: "))
        except ValueError:
            print("Invalid input. Please enter a numeric value for Book ID.\n")
            continue
        book = find_book_by_id(book_id)
        
        # Check if book found
        if  not book:
            print(f"Book with ID {book_id} not found.\n")
            continue
            
        try:
            num_copies = int(input("Enter number of copies to return: "))
        except ValueError:
            print("Invalid input. Please enter numeric values for number of copies.\n")
            continue      
        
        # Validation in num_copies
        if num_copies <= 0:
            print("Number of Books must be greater than zero.")
            continue        
        
        print("\n Return Book")
        print(book.return_book(num_copies))
            
    
    # Exit the program
    elif choice == 4:
        print("Exiting the library. Thank you!")
        break
    
    # Add New Book
    elif choice == 5:
        title = input("Enter the book title: ")
        author = input("Enter the book author: ")
        try:
            availability = int(input("Enter number of book copies: "))
            if availability <= 0:
                print("Number of copies must be greater than zero.")
                continue
        except ValueError:
            print("Invalid input. Please enter a numeric value.")
            continue
            
        new_book_id = max(book.book_id for book in books) + 1
        books.append(Book(new_book_id, title, author, availability))
        print(f"Book '{title}' added successfully with ID {new_book_id}")

    # Remove Book
    elif choice == 6:
        try:
            book_id = int(input("Enter the Book ID to remove: "))
        except ValueError:
            print("Invalid input. Please enter a numeric value.")
            continue

        book = find_book_by_id(book_id)
        if not book:
            print(f"No book found with ID {book_id}")
            continue

        books.remove(book)
        print(f"Book ID {book_id} has been removed successfully.")

        
        
    
    # Handle invalid choice
    else:
        print("Invalid choice. Please enter a correct option (1-6).\n")
        