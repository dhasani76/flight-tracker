import os
from twilio.rest import Client

class NotificationManager:

    def __init__(self):
        self.client = Client(os.environ.get("TWILIO_ACCOUNT_SID"), os.environ.get("TWILIO_AUTH_TOKEN"))

    def send_sms(self, message):
        """
        Send a SMS notification when a flight is found.
        Args:
            message: (str): The content of the message to be sent.
        Returns:
            None
        """

        message = self.client.messages.create(
            from_=os.environ.get("TWILIO_PHONE_NUMBER"),
            body=message,
            to=os.environ.get("MY_PHONE_NUMBER")
        )
        print(message.sid)

    def send_whatsapp(self, notification_message):
        message = self.client.messages.create(
            from_=os.environ.get("TWILIO_PHONE_NUMBER"),
            body=notification_message,
            to=os.environ.get("MY_PHONE_NUMBER")
        )
        print(message.sid)
