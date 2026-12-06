# Email Sending

# import smtplib
# sender_mail = "prasannakarumanchi20@gmail.com"
# receiver_mail = "tharuny.begumpet@gmail.com"
# password = "igckbcksxhvldzkw"
# msg = '''Hi Dear,
# I just want to share you something that I miss you sooo much rey!
# And you are the best person I met in this class.

# Thanks & Regards,
# Prasanna Karumanchi'''

# server = smtplib.SMTP("smtp.gmail.com", 587)
# server.starttls()
# server.login(sender_mail, password)
# server.sendmail(sender_mail, receiver_mail, msg)
# server.quit()
# print("Mail Sent Successfully!")
                   
                    # OR

'''from smtplib import SMTP
from email.mime.multipart import MIMEMultipart
from email.mime.text import MIMEText
# Server configuration
smtp_server = "smtp.gmail.com"
smtp_port = 587
sender_email = "sender@gmail.com"
passkey = "passkey"
def singleEmailSend(to_email:str, subject:str, body:str):
    msg = MIMEMultipart()
    msg['To'] = to_email
    msg['From'] = sender_email
    msg['Subject'] = subject
    msg.attach(MIMEText(body,'plain'))
    try:
        # start server 
        server = SMTP(smtp_server, smtp_port)
        # start server
        server.starttls()
        # login to server 
        server.login(sender_email, passkey)
        # send email
        server.sendmail(from_addr=sender_email,
                        to_addrs=to_email,
                        msg=msg.as_string())
        server.quit()
        return f"Successfully email send to {to_email}"
    except Exception as e:
        return f"Faild To send email because:{e}" 

# Driver Code
to_email = input("Enter Email address:")
subject = input("Enter email Subject:")
body = input("Enter email Body:")
# call singleEmailSend
print(singleEmailSend(to_email, subject, body))'''

# Bulk Email Sending

'''import smtplib

sender = "sender@gmail.com"
password = "passkey"

contacts = [
    {"name": "user1_name", "email": "user1@gmail.com"},
    {"name": "user2_name", "email": "user2@gmail.com"},
    {"name": "user3_name", "email": "user3@gmail.com"},
]

server = smtplib.SMTP("smtp.gmail.com", 587)
server.starttls()
server.login(sender, password)

for contact in contacts:

    msg = f"""Hi {contact["name"]},

Hope you are doing well.

I am very excited to share this news with you.
I have just learnt how to send emails using Python.

Thanks & Regards,
Prasanna Karumanchi
"""

    server.sendmail(sender, contact["email"], msg)
    print(f"Mail sent to {contact['email']}")

server.quit()

print("All emails sent successfully!")'''

# Bulk Email Sending with Subject

'''import smtplib
from email.message import EmailMessage
sender = "sender@gmail.com"
password = "passkey"

contacts = [
    {"name": "user1_name", "email": "user1@gmail.com"},
    {"name": "user2_name", "email": "user2@gmail.com"},
    {"name": "user3_name", "email": "user3@gmail.com"},
]
server = smtplib.SMTP("smtp.gmail.com", 587)
server.starttls()
server.login(sender, password)
for contact in contacts:
    msg = EmailMessage()
    msg["From"] = sender
    msg["To"] = contact["email"]
    msg["Subject"] = f"Hello {contact['name']}!"
    message = f"""Hi {contact["name"]},

Hope you are doing well.

I am very excited to share this news with you.
I have just learnt how to send emails using Python
and I am very interested in learning new things ahead.

Thanks & Regards,
Prasanna Karumanchi
"""
    msg.set_content(message)
    server.send_message(msg)
    print(f"Mail sent to {contact['email']}")
server.quit()
print("All emails sent successfully!")'''

# Sending Attachment

'''import smtplib
from email.message import EmailMessage
sender = "sender@gmail.com"
receiver = "receiver@gmail.com"
password = "passkey"
# 1. Create a file containing prime numbers from 2 to 100
with open("prime_numbers.txt", "w") as file:
    for num in range(2, 101):
        is_prime = True
        for i in range(2, int(num ** 0.5) + 1):
            if num % i == 0:
                is_prime = False
                break
        if is_prime:
            file.write(str(num) + "\n")

# 2. Create the email
msg = EmailMessage()
msg["From"] = sender
msg["To"] = receiver
msg["Subject"] = "Prime Numbers"
msg.set_content("""Hi,
Please find the prime numbers from 2 to 100 attached.

Thanks & Regards,
Prasanna Karumanchi
""")
# 3. Attach the file
with open("prime_numbers.txt", "rb") as file:
    file_data = file.read()
msg.add_attachment(
    file_data,
    maintype="text",
    subtype="plain",
    filename="prime_numbers.txt"
)
# 4. Send the email
server = smtplib.SMTP("smtp.gmail.com", 587)
server.starttls()
server.login(sender, password)
server.send_message(msg)
server.quit()
print("Mail sent successfully with attachment!")'''

# Testing Email Sending

'''import smtplib
sender = "sender@gmail.com"
receiver = "receiver@gmail.com"
password = "passkey"
msg = """Hi dear
Hope you are doing well. I am very excited to share this news with you.
I have just learnt to how to send an Email using python built-in modules and functions
and i am very intrested to learn new things ahead.

Thanks & Regard,
Prasanna Karumanchi"""
server = smtplib.SMTP("smtp.gmail.com",587)
server.starttls()
server.login(sender,password)
server.sendmail(sender,receiver,msg)
server.quit()
print("Mail Sent Successfully!")'''