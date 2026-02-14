from django.shortcuts import render,redirect
from django.contrib.auth.decorators import login_required
from django.contrib.auth.hashers import check_password
from django.contrib.auth import authenticate,login,logout
from django.contrib import messages
from django.contrib.auth import update_session_auth_hash
from app.models import *
from app.forms import *

def home(r):
    return render(r,'home.html')

def log_inpage(r):
    if r.method=='POST':
        username=r.POST.get('username')
        password=r.POST.get('password')
        user=authenticate(r, username=username, password=password)
        if user:
            login(r,user)
            messages.success(r,'successfully login')
            return redirect('home')
        else:
            messages.warning(r,'invalid credentials')
        return redirect('log_inpage')
    return render(r,'log_inpage.html')

def log_out(r):
    logout(r)
    return redirect('log_inpage')

def sign_uppage(r):
    if r.method=='POST':
        username=r.POST.get('username')
        email=r.POST.get('email')
        password=r.POST.get('password')
        user_type=r.POST.get('user_type')
        confirm_password=r.POST.get('confirm_password')

        user_exists=Coustomusermodel.objects.filter(username=username).exists()
        if user_exists:
            messages.warning(r,'username already exista')
            return redirect('sign_uppage')
        if password==confirm_password:
            Coustomusermodel.objects.create_user(
                username=username,
                email=email,
                user_type=user_type,
                password=password
                
            )
            messages.success(r,'succcessfully added data')
            return redirect('log_inpage')
        else:
            messages.warning(r,'both password not mathched')   
            return redirect('sign_uppage')
    return render(r,'sign_uppage.html')

def cng_pass(r):
    current_user=r.user

    if r.method=='POST':
           current_password=r.POST.get('current_password')
           new_password=r.POST.get('new_password')
           confirm_password=r.POST.get('confirm_password')

           if check_password(current_password,current_user.password):
            if new_password==confirm_password:
                current_user.set_password(new_password)
                current_user.save()
                update_session_auth_hash(r,current_user)
                return redirect('log_inpage')
    return render(r,'cng_pass.html')


def profilelist(r):
    profile_data=Profile.objects.all()
    return render(r,'Profile/profilelist.html',{'profile_data':profile_data})

def add_profile(r):
    if r.method=='POST':
        skills=r.POST.get('skills')
        experience=r.POST.get('experience')
        resume=r.FILES.get('resume')
        
        Profile.objects.create(
            user=r.user,
            skills=skills,
            experience=experience,
            resume=resume
        )
        return redirect('profilelist')
    
    return render(r,'Profile/add_profile.html')

def edit_profile(r,id):
    e_profile=Profile.objects.get(id=id)
    if r.method=='POST':
        e_profile.skills=r.POST.get('skills')
        e_profile.experience=r.POST.get('experience')
        e_profile.resume=r.FILES.get('resume')
        e_profile.save()
        return redirect('profilelist')
   
    return render(r,'Profile/edit_profile.html',{'e_profile':e_profile})

def delete_profile(r,id):
    Profile.objects.get(id=id).delete()
    return redirect('profilelist')


def Joblist(r):
    job=Job.objects.all()
    return render(r,'Job/Joblist.html',{'job':job})

def addjob(r):
    job_form=JobForm()
    if r.method=='POST':
        job_form=JobForm(r.POST)
        if job_form.is_valid():
            job=job_form.save(commit=False)
            job.posted_by= r.user
            job.save()
            return redirect('Joblist')
    return render(r,'Job/addjob.html',{'job_form':job_form})

def edit_job(r,id):
    jobs=Job.objects.get(id=id)
    job_form=JobForm(instance=jobs)
    if r.method=='POST':
        job_form=JobForm(r.POST,instance=jobs)
        if job_form.is_valid():
            job=job_form.save(commit=False)
            job.posted_by=r.user
            job.save()
            return redirect('Joblist')
    return render(r,'Job/addjob.html',{'job_form':job_form})

def delete_job(r,id):
    Job.objects.get(id=id).delete()
    return redirect('Joblist')