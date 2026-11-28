from django.shortcuts import render,redirect
from django.contrib.auth import authenticate, login,logout
from django.contrib import messages
from django.contrib.auth.models import User

# Create your views here.
def login_view(request):
    if request.method =="POST":
        username=request.POST.get('username')
        password=request.POST.get('password')
        user=authenticate(request, username=username,password=password)
        if user is not None:
            login(request,user)
            return redirect('client_site:dashboard')
        else:
            messages.error(request, "Invalid credentials")
    return render(request, 'authentication_view/login.html')





def register_view(request): 

    # If user is already logged in, redirect to home


    if request.method == "POST":

        firstname = request.POST.get('firstname', '').strip()
        lastname = request.POST.get('lastname', '').strip()
        email = request.POST.get('email', '').strip().lower()
        phonenumber = request.POST.get('phonenumber', '').strip()
        password = request.POST.get('password', '')
        confirm_password = request.POST.get('confirm', '')

        # Check required fields
        if not firstname or not email or not password:
            messages.error(request, 'Please fill in all required fields.')
            return render(request, 'register.html')

        # Check if passwords match
        if password != confirm_password:
            messages.error(request, 'Passwords do not match.')
            return render(request, 'register.html')

        # Check password length
        if len(password) < 6:
            messages.error(
                request,
                'Password must be at least 6 characters long.'
            )
            return render(request, 'register.html')

        # Check if email already exists
        if User.objects.filter(email=email).exists():
            messages.error(request, 'This email is already registered.')
            return render(request, 'register.html')

        # Create the user
        user = User.objects.create_user(
            username=firstname+lastname,
            email=email,
            password=password,
            first_name=firstname,
            last_name=lastname
        )

        messages.success(
            request,
            'Your account has been created successfully.'
        )

        return redirect('login')

    return render(request, 'authentication_view/register.html')

        
        
