from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.decorators import login_required
from .models import Job, Application
from .forms import JobForm


# HOME PAGE – JOB LIST + SEARCH
def job_list(request):
    query = request.GET.get('q')
    if query:
        jobs = Job.objects.filter(title__icontains=query)
    else:
        jobs = Job.objects.all()
    return render(request, 'job_list.html', {'jobs': jobs})


# POST JOB
@login_required
def post_job(request):
    if request.method == 'POST':
        form = JobForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('job_list')
    else:
        form = JobForm()
    return render(request, 'post_job.html', {'form': form})


# APPLY FOR JOB
@login_required
def apply_job(request, job_id):
    job = get_object_or_404(Job, id=job_id)
    Application.objects.create(job=job, applicant=request.user)
    return redirect('job_list')


# VIEW APPLICATIONS
@login_required
def applications(request):
    apps = Application.objects.filter(applicant=request.user)
    return render(request, 'applications.html', {'applications': apps})


# REGISTER USER  ✅ (THIS FIXES YOUR ERROR)
def register(request):
    if request.method == 'POST':
        form = UserCreationForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('login')
    else:
        form = UserCreationForm()
    return render(request, 'register.html', {'form': form})