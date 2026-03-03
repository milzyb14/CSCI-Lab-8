"""
8.3
T-Shirt: Write a function called make_shirt() that accepts a size and the text of a message that should be printed on the shirt. 
The function should print a sentence summarizing the size of the shirt and the message printed on it. 
Call the function once using positional arguments to make a shirt. Call the function a second time using keyword arguments.
"""

def make_shirt(size, message):
    """Display information about a shirt."""
    print(f"\nYou ordered a {size}-size shirt with the message '{message}' on it.")
make_shirt('medium', 'this guy needs a beer')
make_shirt(message='party in the back, business in the front', size='medium')
