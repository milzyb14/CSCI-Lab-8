"""
8.3
T-Shirt: Write a function called make_shirt() that accepts a size and the text of a message that should be printed on the shirt. 
The function should print a sentence summarizing the size of the shirt and the message printed on it. 
Call the function once using positional arguments to make a shirt. Call the function a second time using keyword arguments.
"""

def make_shirts(size='Large', message='I love Python'):
    """Display information about a shirt."""
    print(f"\nYou ordered a {size}-size shirt with the message '{message}' on it.")

make_shirts()
make_shirts('Medium')
make_shirts('Small', "I learned Java and all I got was this shirt")

"""
8.4
Large Shirts: Modify the make_shirt() function so that shirts are large by default with a message that reads I love Python. 
Make a large shirt and a medium shirt with the default message, and a shirt of any size with a different message.
"""

