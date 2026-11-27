from django.http import HttpResponse
from django.shortcuts import render,redirect,get_object_or_404
from .models import User,Job
from django.contrib.auth.decorators import login_required
from .models import Application
from django.contrib.auth.hashers import make_password, check_password
from django.db.models import Q
from functools import wraps
from django.views.decorators.http import require_POST

def session_login_required(view_func):
    @wraps(view_func)
    def wrapper(request, *args, **kwargs):

        user_id = request.session.get("user_id")

        if not user_id:
            return redirect("login")

        if not User.objects.filter(id=user_id).exists():
            request.session.flush()
            return redirect("login")

        return view_func(request, *args, **kwargs)

    return wrapper

def home(request):
    return render(request,"home.html")


def register(request):
    if request.method == "POST":
        name = request.POST["name"].strip()
        email = request.POST["email"].strip().lower()
        password = request.POST["password"]

        if User.objects.filter(email=email).exists():
            return render(request, "register.html", {
                "error": "This email is already registered."
            })

        if len(password) < 8:
            return render(request, "register.html", {
                "error": "Password must be at least 8 characters long."
            })

        User.objects.create(
            name=name,
            email=email,
            password=make_password(password)
        )

        return redirect("login")

    return render(request, "register.html")


def login(request):
    if request.method == "POST":
        email = request.POST["email"]
        password = request.POST["password"]

        try:
            user = User.objects.get(email=email)

            if check_password(password, user.password):
                request.session.cycle_key()
                request.session["user_id"] = user.id
                return redirect("/dashboard/")

            # Old plain-text account ko upgrade karna
            elif user.password == password:
                user.password = make_password(password)
                user.save(update_fields=["password"])

                request.session.cycle_key()
                request.session["user_id"] = user.id
                return redirect("/dashboard/")

            else:
                raise User.DoesNotExist

        except User.DoesNotExist:
            return render(request, "login.html", {
                "error": "Invalid Email Or Password"
            })

    return render(request, "login.html")

@session_login_required
def dashboard(request):
    return render(request,"dashboard.html")

def logout(request):
    request.session.flush()
    return redirect("/login/")

@session_login_required
def post_job(request):
    if request.method == "POST":

        user = User.objects.get(
            id=request.session["user_id"]
        )

        Job.objects.create(
            title=request.POST["title"],
            company=request.POST["company"],
            location=request.POST["location"],
            salary=request.POST["salary"],
            description=request.POST["description"],
            created_by=user
        )

        return redirect("job_list")

    return render(request, "job_form.html")

def job_list(request):
    query = request.GET.get("search")

    if query:
        jobs = Job.objects.filter(
            Q(title__icontains=query) |
            Q(company__icontains=query)
        )
    else:
        jobs = Job.objects.all()

    return render(request, "job_list.html", {
        "jobs": jobs,
        "query": query
    })


def job_detail(request,job_id):
    job=Job.objects.get(id=job_id)
    return render(request,"job_detail.html",{"job":job})

# @login_required
def apply_job(request, job_id):
    if "user_id" not in request.session:
        return redirect("login")
    user=User.objects.get(id=request.session["user_id"])
    job=Job.objects.get(id=job_id)
    if Application.objects.filter(applicant=user,job=job).exists():
        return HttpResponse("You have already applied for this job.")
    Application.objects.create(job=job,applicant=user)
    return HttpResponse("Applied Submitted Successfully")

def my_applications(request):
    if "user_id" not in request.session:
        return redirect("login")
    user=User.objects.get(id=request.session["user_id"])
    applications=Application.objects.filter(applicant=user)
    return render(request,"my_applications.html",{"applications":applications})

@session_login_required
def edit_job(request, job_id):

    user = User.objects.get(
        id=request.session["user_id"]
    )

    job = get_object_or_404(
        Job,
        id=job_id,
        created_by=user
    )

    if request.method == "POST":

        job.title = request.POST["title"]
        job.company = request.POST["company"]
        job.location = request.POST["location"]
        job.salary = request.POST["salary"]
        job.description = request.POST["description"]

        job.save()

        return redirect("job_list")

    return render(request, "edit_job.html", {"job": job})

@session_login_required
@require_POST
def delete_job(request, job_id):

    user = User.objects.get(
        id=request.session["user_id"]
    )

    job = get_object_or_404(
        Job,
        id=job_id,
        created_by=user
    )

    job.delete()

    return redirect("job_list")
