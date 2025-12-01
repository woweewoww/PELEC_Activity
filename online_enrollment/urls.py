from django.urls import path
from . import views

urlpatterns = [

    path("student/", views.student_list, name="student_list"),
    path("students/add/", views.add_student, name="add_student"),
    path("students/edit/<int:id>/", views.edit_student, name="edit_student"),
    path("students/delete/<int:id>/", views.delete_student, name="delete_student"),

    path("subjects/", views.subject_list, name="subject_list"),
    path("subjects/add/", views.add_subject, name="add_subject"),
    path("subjects/edit/<int:id>/", views.edit_subject, name="edit_subject"),
    path("subjects/delete/<int:id>/", views.delete_subject, name="delete_subject"),

    path("instructor/", views.instructor_list, name="instructor_list"),
    path("instructors/add/", views.add_instructor, name="add_instructor"),
    path("instructors/edit/<int:id>/", views.edit_instructor, name="edit_instructor"),
    path("instructors/delete/<int:id>/", views.delete_instructor, name="delete_instructor"),

    path("enrollment/", views.enrollment_list, name="enrollment_list"),
    path("enrollments/add/", views.add_enrollment, name="add_enrollment"),
    path("enrollments/edit/<int:id>/", views.edit_enrollment, name="edit_enrollment"),
    path("enrollments/delete/<int:id>/", views.delete_enrollment, name="delete_enrollment"),

    path("famInfo/", views.family_list, name="family_list"),
    path("famInfo/add/", views.add_family, name="add_family"),
    path("famInfo/edit/<int:id>/", views.edit_family, name="edit_family"),
    path("famInfo/delete/<int:id>/", views.delete_family, name="delete_family"),
]
