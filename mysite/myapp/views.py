from django.shortcuts import render, redirect
from django.contrib.auth import login, authenticate, logout
from django.contrib.auth.decorators import login_required
from .forms import CustomUserCreationForm, CustomAuthenticationForm
from django.contrib import messages
from django.core.mail import send_mail
from django.conf import settings
from django.contrib.auth import login


def register_view(request):
    if request.method == "POST":
        form = CustomUserCreationForm(request.POST)
        if form.is_valid():
            user = form.save()

            login(request, user)

            # Send welcome email
            subject = "Welcome to My Website!"
            message = f"Hi {user.name}, thank you for registering with {user.email}."
            from_email = settings.DEFAULT_FROM_EMAIL
            recipient_list = [user.email]

            send_mail(subject, message, from_email, recipient_list, fail_silently=False)

            messages.success(request, "Registration successful! A confirmation email has been sent.")
            return redirect("home")
        else:
            messages.error(request, "Registration failed. Please check the form.")
    else:
        form = CustomUserCreationForm()
    return render(request, "myapp/register.html", {"form": form})


def login_view(request):
    if request.method == "POST":
        form = CustomAuthenticationForm(request, data=request.POST)
        if form.is_valid():
            user = form.get_user()
            login(request, user)
            messages.success(request, "Login successful")
            return redirect("home")
        else:
            messages.error(request, "Invalid email or password ")   
    else:
        form = CustomAuthenticationForm()

    return render(request, "myapp/login.html", {"form": form})



@login_required
def home_view(request):
    return render(request, "myapp/home.html")


@login_required
def add_more_details_view(request):
    if request.method == "POST":
        dob = request.POST.get("dob")
        aadhar = request.POST.get("aadhar")
         
        request.session['dob'] = dob
        request.session['aadhar'] = aadhar
        
        return redirect('show_profile')
    
    return render(request, "myapp/add_more_details.html")


@login_required
def show_profile_view(request):
     
    dob = request.session.get('dob', None)
    aadhar = request.session.get('aadhar', None)
    
    context = {
        "dob": dob,
        "aadhar": aadhar
    }
    return render(request, "myapp/show_profile.html", context)


def logout_view(request):
    logout(request)
    return redirect("login")


