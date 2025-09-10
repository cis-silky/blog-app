from celery import shared_task
from django.core.mail import send_mail
import time


# @shared_task is a decorator that turns the function into a Celery task
@shared_task
def send_welcome_email(user_email):
    subject = "Welcome to My Blog App."
    message = "Thank you for registering with us!"
    send_mail(subject, message, "noreply@example.com", [user_email])


@shared_task
def print_hello():
    print("Hello from Celery Beat!")


@shared_task
def mailer():
    print(">>> Sending mails...")
    for i in range(1, 5):
        time.sleep(3)
        print(f">>> Mail-{i} sent")

@shared_task
def uploader():
    print(">>> Uploading started...")
    for i in range(1, 6):
        time.sleep(2)
        print(f">>> File-{i} uploaded")
