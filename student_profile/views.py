from django.shortcuts import render
from django.contrib.auth.decorators import login_required

@login_required
def student_profile(request):
    student = request.user
    return render(request, 'student_profile.html', {'student': student})
