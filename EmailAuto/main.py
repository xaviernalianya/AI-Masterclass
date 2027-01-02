import smtplib, os
from email.mime.text import MIMEText
from dotenv import load_dotenv

load_dotenv()

def send_email(to, subject, body):
    msg = MIMEText(body)
    msg["Subject"] = subject
    msg["From"] = os.getenv("GMAIL_ADDRESS")
    msg["To"] = to

    with smtplib.SMTP_SSL("smtp.gmail.com", 465) as server:
        server.login(
            os.getenv("GMAIL_ADDRESS"),
            os.getenv("GMAIL_APP_PASSWORD")
        )
        server.send_message(msg)
        print(f"Sent to {to}")

# Test it
send_email(
    to="xaviernyongesa0@gmail.com",
    subject="Weekly Report",
    body="Hello Kamau,\nYour weekly sales report is attached.\n\nRegards"
)