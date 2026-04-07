import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'config.settings')

django.setup()

from users.models import User

DEFAULT_PASSWORD = os.environ.get('SEED_PASSWORD', 'Pass1234!')


def create_user(username, email, role, is_staff=False, is_superuser=False):
    if User.objects.filter(username=username).exists():
        return
    user = User(username=username, email=email, role=role, is_staff=is_staff, is_superuser=is_superuser)
    user.set_password(DEFAULT_PASSWORD)
    user.save()


create_user('admin', 'admin@example.com', 'ADMIN', is_staff=True, is_superuser=True)
create_user('analyst', 'analyst@example.com', 'ANALYST')
create_user('viewer', 'viewer@example.com', 'VIEWER')

print('Seed complete. Password:', DEFAULT_PASSWORD)
