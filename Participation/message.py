"""
8-9 Make a list containing a series of short text messages. 
Pass the list to a function called show_messages(), which prints each text message. 
"""
def show_messages(messages):
    """Print each text message."""
    if not messages:
        print("No messages to print.")
        return
        for message in messages:
            print(message)

def send_messages(unsent_messages, sent_messages):
    while unsent_messages:
        message = unsent_messages.pop() 
        print(f"Sending:\n(message)")
        print()
        sent_messages.append(message)



messages = ['Where is my super suit?!?', 'Our deepest fear is not that we are inadequate.', 'Functions are useful']
sent_messages = []
send_messages(messages, sent_messages)


show_messages(messages)
show_messages(sent_messages)
""" 
8-10
Building on exercise 8-9, write a function called send_messages() that prints each text message and moves each message to a new list 
called sent_messages as it is printed. After calling the function, print both of your lists to make sure the messages 
were moved correctly.
"""

def send_messages(messages, sent_messages):
    """Print each text message and move it to sent_messages."""
    while messages:
        current_message = messages.pop(0)  # Remove the first message
        print(current_message)
        sent_messages.append(current_message)  # Add it to sent_messages
text_messages = ['Where is my super suit?!?', 'Our deepest fear is not that we are inadequate.', 'Functions are useful']
sent_messages = []
send_messages(text_messages, sent_messages)
print("Original list of messages:", text_messages)
print("Sent messages:", sent_messages)  

"""
8-11
Archive Message 
Building on exercise 8-10, call the function send_message() with a copy of the list of messages. After calling the function, 
print both of your lists to show that the original list has retained its messages.
"""
def send_messages(messages, sent_messages):
    """Print each text message and move it to sent_messages."""
    while messages:
        current_message = messages.pop(0)  # Remove the first message
        print(current_message)
        sent_messages.append(current_message)  # Add it to sent_messages
text_messages = ['Where is my super suit?!?', 'Our deepest fear is not that we are inadequate.', 'Functions are useful']
sent_messages = []              
send_messages(text_messages[:], sent_messages)  # Pass a copy of the list
print("Original list of messages:", text_messages)
print("Sent messages:", sent_messages)
