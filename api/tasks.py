
import time
from celery import shared_task


@shared_task
def send_welcome_email_task(user_email):
    print(f"Начинаем отправку письма: {user_email}")

    time.sleep(5)

    print(f"Письмо успешно отправлено: {user_email}")

    return f"Email sent to {user_email}"


@shared_task
def clear_expired_cache_task():
    print("Beat Task: Cleaning expired items...")
