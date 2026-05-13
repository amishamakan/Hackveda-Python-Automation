import smtplib
from email.mime.text import MIMEText

sender_email = "amishamakan06@gmail.com"
app_password = "eincvedcqthaiohv"

receiver_email = "amishamakan06@gmail.com"

subject = "Hackveda Python Automation Test"

body = """
Hello,

This email was sent successfully using Python SMTP automation.

Project: Hackveda Business Operations Scripts in Python

Regards,
Amisha
"""

message = MIMEText(body)

message["Subject"] = subject
message["From"] = sender_email
message["To"] = receiver_email

try:
    server = smtplib.SMTP("smtp.gmail.com", 587)

    server.starttls()

    server.login(sender_email, app_password)

    server.sendmail(
        sender_email,
        receiver_email,
        message.as_string()
    )

    print("Email sent successfully!")

    server.quit()

except Exception as e:
    print("Error:", e)