from django.dispatch import receiver
from blogApp import signals

@receiver(signals.post_created_signal)
def post_created_signal(sender, user, post, **kwargs):
    print("----------------------------------------------------------------")
    print(f"Post titled '{post.title}' created by user '{user.username}'")
