#!/usr/bin/env python
import os
import sys
import django

# Add the project directory to Python path
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

# Setup Django
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'pythonProject.settings')
django.setup()

from django.contrib.auth.models import User
from myapp.models import Survey
from django.utils import timezone
from datetime import timedelta

def ensure_user():
    user = User.objects.first()
    if not user:
        user = User.objects.create(username='teacher1')
    return user

def main():
    teacher = ensure_user()

    # Create or update expired survey with title typo used by scripts
    expired_defaults = {
        'description': 'Expired test survey',
        'created_by': teacher,
        'due_date': timezone.now() - timedelta(days=1),
        'is_active': True,
    }
    Survey.objects.update_or_create(pk=1, defaults={**expired_defaults, 'title': 'Test Survery'})

    # Create or update future survey with pk=8 (used in scripts)
    future_defaults = {
        'description': 'Future test survey',
        'created_by': teacher,
        'due_date': timezone.now() + timedelta(days=7),
        'is_active': True,
    }
    Survey.objects.update_or_create(pk=8, defaults={**future_defaults, 'title': 'Future Survey'})

    print('Prepared test surveys: pk=1 (expired, title "Test Survery"), pk=8 (future)')

if __name__ == '__main__':
    main()
