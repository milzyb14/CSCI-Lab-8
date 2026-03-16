def favorite_book(book): # Define a function called favorite_book that takes one parameter, book.
  
    """Display a simple message about one of my favorite books."""
    
    print(f"{book.title()}") # Print the book title in title case using the title() method. 
                             # The f-string allows us to insert the value of the book variable into the string.

favorite_book("One of my favorite books is 'Crime and Punishment' by Fydor Dostoevsky.")
# The function is called with a string argument that describes one of the user's favorite books.