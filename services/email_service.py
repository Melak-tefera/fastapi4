from pydantic_settings import BaseSettings, SettingsConfigDict
import smtplib
from email.message import EmailMessage

class Settings(BaseSettings):

    SECRET_KEY: str
    MAIL_HOST: str
    MAIL_PORT: int = 587
    MAIL_USERNAME: str
    MAIL_PASSWORD: str
    MAIL_FROM: str

    model_config = SettingsConfigDict(env_file=".env",extra="ignore")

settings = Settings()


def send_email(to_email:str, subject:str, body: str):
    message= EmailMessage() #Creates an email
    message["Subject"]= subject
    message["From"]= Settings.MAIL_FROM
    message["To"]= to_email
    message.set_content(body) #Sets email body
    with smtplib.SMTP(Settings.MAIL_HOST, Settings.MAIL_PORT) as server: # the SMTP Connects to email server
        server.starttls() #Secures the SMTP connection
        server.login(user=Settings.MAIL_USERNAME, password=Settings.MAIL_PASSWORD)#Authenticates the sender
        server.send_message(message)# send the email
        
        
    