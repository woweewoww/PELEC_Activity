
# from django.shortcuts import render, redirect, get_object_or_404
# from .models import Subject, Enrollment, Instructor, Student, FamilyInformation
# from .forms import StudentForm
# from .models import Student
# from django.http import HttpResponse
# from django.views import View
# from .models import *


# def subject(request):
#     subject = Subject.objects.all()

#     return render(request, 'subjects.html', {'subjects' : subject})

# def enrollment(request):
#     enrollment = Enrollment.objects.all()

#     return render(request, 'enrollment.html', {'enrollment' : enrollment})

# def instructor(request):
#     instructor = Instructor.objects.all()

#     return render(request, 'instructor.html', {'instructor' : instructor})

# def student(request):
#     student = Student.objects.all()

#     return render(request, 'student.html', {'student' : student})

# def famInfo(request):
#     famInfo = FamilyInformation.objects.all()

#     return render(request, 'FamilyInformation.html', {'FamilyInformation' : famInfo})


# def student_list(request):
#     students = Student.objects.all()
#     return render(request, "student_list.html", {"students": students})


# def add_student(request):
#     if request.method == "POST":
#         form = StudentForm(request.POST)
#         if form.is_valid():
#             form.save()
#             return redirect("student_list")
#     else:
#         form = StudentForm()

#     return render(request, "add_student.html", {"form": form})


# def edit_student(request, id):
#     student = get_object_or_404(Student, id=id)
#     form = StudentForm(request.POST or None, instance=student)

#     if form.is_valid():
#         form.save()
#         return redirect("student_list")

#     return render(request, "edit_student.html", {"form": form})


# def delete_student(request, id):
#     student = get_object_or_404(Student, id=id)
#     student.delete()
#     return redirect("student_list")


from django.shortcuts import render, redirect, get_object_or_404
from .models import Student, Subject, Instructor, Enrollment, FamilyInformation
from .forms import (
    StudentForm, SubjectForm, InstructorForm,
    EnrollmentForm, FamilyInformationForm
)

# ---------------- STUDENT ----------------

def student_list(request):
    students = Student.objects.all()
    return render(request, "student_list.html", {"students": students})

def add_student(request):
    if request.method == "POST":
        form = StudentForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect("student_list")
    else:
        form = StudentForm()
    return render(request, "add_student.html", {"form": form})

def edit_student(request, id):
    student = get_object_or_404(Student, id=id)
    form = StudentForm(request.POST or None, instance=student)
    if form.is_valid():
        form.save()
        return redirect("student_list")
    return render(request, "edit_student.html", {"form": form})

def delete_student(request, id):
    student = get_object_or_404(Student, id=id)
    student.delete()
    return redirect("student_list")


# ---------------- SUBJECT ----------------

def subject_list(request):
    subjects = Subject.objects.all()
    return render(request, "subject_list.html", {"subjects": subjects})

def add_subject(request):
    if request.method == "POST":
        form = SubjectForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect("subject_list")
    else:
        form = SubjectForm()
    return render(request, "add_subject.html", {"form": form})

def edit_subject(request, id):
    subject = get_object_or_404(Subject, id=id)
    form = SubjectForm(request.POST or None, instance=subject)
    if form.is_valid():
        form.save()
        return redirect("subject_list")
    return render(request, "edit_subject.html", {"form": form})

def delete_subject(request, id):
    subject = get_object_or_404(Subject, id=id)
    subject.delete()
    return redirect("subject_list")


# ---------------- INSTRUCTOR ----------------

def instructor_list(request):
    instructors = Instructor.objects.all()
    return render(request, "instructor_list.html", {"instructors": instructors})

def add_instructor(request):
    if request.method == "POST":
        form = InstructorForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect("instructor_list")
    else:
        form = InstructorForm()
    return render(request, "add_instructor.html", {"form": form})

def edit_instructor(request, id):
    instructor = get_object_or_404(Instructor, id=id)
    form = InstructorForm(request.POST or None, instance=instructor)
    if form.is_valid():
        form.save()
        return redirect("instructor_list")
    return render(request, "edit_instructor.html", {"form": form})

def delete_instructor(request, id):
    instructor = get_object_or_404(Instructor, id=id)
    instructor.delete()
    return redirect("instructor_list")


# ---------------- ENROLLMENT ----------------

def enrollment_list(request):
    enrollments = Enrollment.objects.all()
    return render(request, "enrollment_list.html", {"enrollments": enrollments})

def add_enrollment(request):
    if request.method == "POST":
        form = EnrollmentForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect("enrollment_list")
    else:
        form = EnrollmentForm()
    return render(request, "add_enrollment.html", {"form": form})

def edit_enrollment(request, id):
    enrollment = get_object_or_404(Enrollment, id=id)
    form = EnrollmentForm(request.POST or None, instance=enrollment)
    if form.is_valid():
        form.save()
        return redirect("enrollment_list")
    return render(request, "edit_enrollment.html", {"form": form})

def delete_enrollment(request, id):
    enrollment = get_object_or_404(Enrollment, id=id)
    enrollment.delete()
    return redirect("enrollment_list")


# ---------------- FAMILY INFO ----------------

def family_list(request):
    families = FamilyInformation.objects.all()
    return render(request, "family_list.html", {"families": families})

def add_family(request):
    if request.method == "POST":
        form = FamilyInformationForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect("family_list")
    else:
        form = FamilyInformationForm()
    return render(request, "add_family.html", {"form": form})

def edit_family(request, id):
    family = get_object_or_404(FamilyInformation, id=id)
    form = FamilyInformationForm(request.POST or None, instance=family)
    if form.is_valid():
        form.save()
        return redirect("family_list")
    return render(request, "edit_family.html", {"form": form})

def delete_family(request, id):
    family = get_object_or_404(FamilyInformation, id=id)
    family.delete()
    return redirect("family_list")
