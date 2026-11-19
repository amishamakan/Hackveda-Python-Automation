
import os
import smtplib
from email.mime.text import MIMEText

sender_email = os.getenv("GMAIL_ADDRESS")
app_password = os.getenv("GMAIL_APP_PASSWORD")
receiver_email = os.getenv("RECEIVER_EMAIL", sender_email)

if not sender_email or not app_password:
    raise ValueError("Gmail environment variables are missing.")

subject = "Automated Email"
body = "Hello! This is an automated email sent using Python."

message = MIMEText(body)
message["Subject"] = subject
message["From"] = sender_email
message["To"] = receiver_email

try:
    with smtplib.SMTP_SSL("smtp.gmail.com", 465) as server:
        server.login(sender_email, app_password)
        server.send_message(message)

    print("Email sent successfully!")

except Exception as error:
    print("Email could not be sent:", error)
