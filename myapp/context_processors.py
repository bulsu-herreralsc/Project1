from .models import SectionRequest
from django.contrib.auth.models import User

def teacher_context(request):
    """
    Context processor to add teacher-specific data to all templates.
    """
    context = {}
    
    # Only add teacher context if user is authenticated and is a teacher
    if request.user.is_authenticated and hasattr(request.user, 'profile'):
        if request.user.profile.role == 'teacher':
            # Count unverified students for the badge
            context['unverified_students_count'] = User.objects.filter(
                profile__role='student',
                profile__is_verified=False
            ).count()
    
    return context

