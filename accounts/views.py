from django.contrib.auth import login
from django.contrib.auth import logout
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.decorators import login_required
from django.shortcuts import redirect, render
from cases.models import Case
from statistics_lab.models import StatisticsTopic

def register(request):
    if request.method == 'POST':
        form = UserCreationForm(request.POST)
        if form.is_valid():
            user=form.save()
            login(request,user)
            return redirect('dashboard')
    else:
        form=UserCreationForm()
    return render(request,'accounts/register.html',{'form':form})

def logout_view(request):
    logout(request)
    return redirect('login')

@login_required
def dashboard(request):
    return render(request,'dashboard.html',{
        'cases': Case.objects.filter(status='published')[:4],
        'topics': StatisticsTopic.objects.all()[:4],
    })

# Create your views here.
