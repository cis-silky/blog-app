from celery import shared_task
from django.core.mail import send_mail


# @shared_task is a decorator that turns the function into a Celery task
@shared_task
def send_welcome_email(user_email):
    subject = "Welcome to My Blog App."
    message = "Thank you for registering with us!"
    send_mail(subject, message, "noreply@example.com", [user_email])


@shared_task
def print_hello():
    print("Hello from Celery Beat!")
