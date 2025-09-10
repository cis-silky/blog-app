from __future__ import absolute_import, unicode_literals
import os
from celery import Celery
from celery.schedules import crontab

# set the default Django settings module
os.environ.setdefault("DJANGO_SETTINGS_MODULE", "project.settings")

app = Celery(
    "project", broker="redis://localhost:6379/0", backend="redis://localhost:6379/0"
)

# Load task modules from all registered Django apps
app.config_from_object("django.conf:settings", namespace="CELERY")
app.autodiscover_tasks()

app.conf.beat_schedule = {
    "print-hello-every-minute": {
        "task": "blogApp.tasks.print_hello",  # task path
        "schedule": crontab(minute="*"),  # every minute
    },
}

# app = Celery('project')
