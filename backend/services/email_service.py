
import os
import smtplib

from email.message import EmailMessage
from dotenv import load_dotenv

load_dotenv()


def send_otp_email(to_email: str, otp: str):
    smtp_host = os.getenv("SMTP_HOST")
    smtp_port = int(os.getenv("SMTP_PORT", "587"))
    smtp_email = os.getenv("SMTP_EMAIL")
    smtp_password = os.getenv("SMTP_PASSWORD", "").replace(" ", "")

    if not all([smtp_host, smtp_email, smtp_password]):
        raise RuntimeError("SMTP configuration is incomplete")

    message = EmailMessage()

    message["Subject"] = "ResearchIQ - Email Verification"
    message["From"] = smtp_email
    message["To"] = to_email

    message.set_content(
        f"""
Hello!

Welcome to ResearchIQ.

Your email verification OTP is:

{otp}

This OTP is valid for 5 minutes.

Please do not share this OTP with anyone.

If you did not request this verification, please ignore this email.

Regards,
ResearchIQ Team
"""
    )

    with smtplib.SMTP(smtp_host, smtp_port, timeout=20) as server:
        server.ehlo()
        server.starttls()
        server.ehlo()

        server.login(smtp_email, smtp_password)
        server.send_message(message)

    return True
