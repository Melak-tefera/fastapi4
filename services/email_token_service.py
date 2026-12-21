from itsdangerous import URLSafeTimedSerializer
from services.email_service import settings

serializer= URLSafeTimedSerializer(settings.SECRET_KEY)
