from django.shortcuts import render, redirect
from django.http import HttpResponse
from django.contrib.auth.decorators import login_required
from django.contrib.auth import authenticate, login, logout

from .models import Assignment, Submission, Course


@login_required
def home(request):
    role = request.user.role
    return HttpResponse(f"Welcome {role} to the Student Management System")


@login_required
def courses(request):
    if request.user.role in ["admin", "lecturer"]:
        courses = Course.objects.all()
        return HttpResponse(f"Courses: {[c.name for c in courses]}")
    else:
        return HttpResponse("You do not have permission")


@login_required
def assignments(request):
    if request.user.role in ["student", "admin"]:
        assignments = Assignment.objects.all()
        return HttpResponse(f"Assignments: {[a.title for a in assignments]}")
    else:
        return HttpResponse("You do not have permission")


@login_required
def submit_assignment(request):
    if request.user.role != "student":
        return HttpResponse("Only students can submit")

    if request.method == "POST":
        assignment_id = request.POST.get("assignment_id")
        content = request.POST.get("content")

        if not assignment_id or not content:
            return HttpResponse("All fields required")

        assignment = Assignment.objects.get(id=assignment_id)

        Submission.objects.create(
            student=request.user,
            assignment=assignment,
            content=content
        )

        return HttpResponse("Submitted successfully")

    assignments = Assignment.objects.all()
    return render(request, "submit.html", {"assignments": assignments})


@login_required
def view_grades(request):
    if request.user.role != "student":
        return HttpResponse("Only students can view grades")

    submissions = Submission.objects.filter(student=request.user)
    return HttpResponse(str([
        f"{s.assignment.title}: {s.grade}" for s in submissions
    ]))


def login_view(request):
    if request.method == "POST":
        username = request.POST.get("username")
        password = request.POST.get("password")

        if not username or not password:
            return HttpResponse("Fields cannot be empty")

        user = authenticate(request, username=username, password=password)

        if user is not None:
            login(request, user)
            return redirect("home")
        else:
            return HttpResponse("Invalid credentials")

    return render(request, "login.html")


def logout_view(request):
    logout(request)
    return redirect("login")