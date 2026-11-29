from django.shortcuts import render,redirect
from django.contrib.auth import logout
from django.contrib.auth.decorators import login_required 

@login_required
def client_dashboard(request):
    return render(request,"client/dashboard.html")


def logout_view(request):
    logout(request)
    return redirect('login')


# Create your views here.
