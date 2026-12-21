from itsdangerous import URLSafeTimedSerializer
from services.email_service import settings

serializer= URLSafeTimedSerializer(settings.SECRET_KEY)

def create_verification_token(email:str):
    return serializer.dumps(email, salt="email-varification")
def verify_verification_token(token:str):
    try:
        email=serializer.loads(token, salt="email-varification", max_age= 3600)
        return email
    except Exception:
        return None
    