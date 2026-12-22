from fastapi import HTTPException, status
from fastapi_mail import FastMail, MessageSchema, ConnectionConfig, MessageType
from pydantic import EmailStr
from typing import List
import os
from dotenv import load_dotenv

load_dotenv()


def email_enabled():
    return os.getenv(
        "ENABLE_EMAIL_DELIVERY", "false"
    ).lower() == "true"


def get_mail_config():

    username = os.getenv("MAIL_USERNAME")
    password = os.getenv("MAIL_PASSWORD")

    if not username or not password:
        raise RuntimeError("Email credentials are missing")

    return ConnectionConfig(
        MAIL_USERNAME=username,
        MAIL_PASSWORD=password,
        MAIL_FROM=username,
        MAIL_PORT=587,
        MAIL_SERVER="smtp.gmail.com",
        MAIL_FROM_NAME="Vantage",
        MAIL_STARTTLS=True,
        MAIL_SSL_TLS=False,
        USE_CREDENTIALS=True,
        VALIDATE_CERTS=True
    )


async def send_conf_email(emails: List[EmailStr]) -> dict:

    if not email_enabled():
        return {"message": "Email notification disabled in demo mode"}

    message = MessageSchema(
        subject="Welcome to Vantage",
        recipients=emails,
        body="<p>Your account has been registered.</p>",
        subtype=MessageType.html
    )

    fm = FastMail(get_mail_config())
    await fm.send_message(message)

    return {"message": "Email has been sent"}


async def send_email(email_data: dict) -> None:

    if not email_enabled():
        return

    recipient = email_data.get("to_email")

    if not recipient:
        raise HTTPException(
            status_code=400,
            detail="Recipient email is missing"
        )

    recipients = (
        recipient if isinstance(recipient, list) else [recipient]
    )

    message = MessageSchema(
        subject=email_data.get("subject"),
        recipients=recipients,
        body=email_data.get("body"),
        subtype=MessageType.plain
    )

    fm = FastMail(get_mail_config())

    try:
        await fm.send_message(message)

    except Exception:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Email cannot be sent"
        )