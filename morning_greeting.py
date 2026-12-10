"""Send a "Привет!" message.

When it runs is the server's business: the backend triggers the script from a
condition, so this module only sends the text and nothing else.
"""
import sys

from calendar_scripts.models import Message, NotificationTransport

sys.path.append('./')

#: Text of the message.
TEXT = 'Привет!'


def handle():
    Message.simple_message(TEXT, NotificationTransport.desktop())

