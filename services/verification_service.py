from services.email_service import send_email
from services.email_token_service import create_verification_token

def send_verification_email(email:str):
    token= create_verification_token(email)
    verification_url = (f"http://localhost:8000/auth/verify-email?token={token}")
    body = f"""
    Welcome!

    Please verify your email by opening this link:

    {verification_url}

    This link expires in one hour.
    """

    send_email(to_email=email,subject="Verify your email",body=body)