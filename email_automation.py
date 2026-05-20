import smtplib
from email.message import EmailMessage
import os


sender_email = "your_email@gmail.com"
sender_password = "your_app_password"

receiver_email = "receiver_email@gmail.com"

subject = "Automated Email from Python"
body = """
Hello,

This email was sent automatically using Python.

Regards,
Maneesh
"""


msg = EmailMessage()

msg['From'] = sender_email
msg['To'] = receiver_email
msg['Subject'] = subject

msg.set_content(body)

file_path = "sample.pdf"   

if os.path.exists(file_path):

    with open(file_path, 'rb') as file:
        file_data = file.read()
        file_name = file.name

    msg.add_attachment(
        file_data,
        maintype='application',
        subtype='octet-stream',
        filename=file_name
    )

    print("Attachment Added Successfully")

else:
    print("File Not Found")


try:
    with smtplib.SMTP_SSL('smtp.gmail.com', 465) as smtp:

        smtp.login(sender_email, sender_password)

        smtp.send_message(msg)

    print("Email Sent Successfully")

except Exception as e:
    print("Error:", e)