from django.shortcuts import render,redirect
from .forms import musician_Form
from .models import musician_model

# Create your views here.
def musician(request):
    if request.user.is_authenticated:
        if request.method == 'POST':
            form = musician_Form(request.POST)
            if form.is_valid():
                print(form.cleaned_data)
                form.save()
        else:
            form = musician_Form()
        return render(request,'musician.html',{'form' : form})
    else:
        return redirect('login')
    

def edit_musician(request , id):
    if request.user.is_authenticated:
        item = musician_model.objects.get(pk=id)     # specific id dara model ta dorlam
        form = musician_Form(instance=item)          # id diye oi form ta fillup korlam
        if request.method == 'POST':
            form = musician_Form(request.POST , instance=item)
            if form.is_valid():
                form.save()
                return redirect('musician')
        else:
            return render(request,'musician.html',{'form' : form})
    else:
        return redirect('login')