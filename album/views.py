from django.shortcuts import render,redirect
from .forms import Album_Form
from .models import Album_Model

# Create your views here.
def album(request):
    if request.user.is_authenticated:
        if request.method == 'POST':
            form = Album_Form(request.POST)
            if form.is_valid():
                 form.save()
        else:
            form = Album_Form()
        return render(request,'album.html',{'form': form})
    else:
        return redirect('login')


def edit(request,id):
    if request.user.is_authenticated:
        item = Album_Model.objects.get(pk=id)
        print(item)
        form = Album_Form(instance=item)
        if request.method == 'POST': 
            form = Album_Form(request.POST , instance=item)
            if form.is_valid():
                form.save()
                return redirect('album')
        return render(request,'album.html',{'form': form})
    else:
        return redirect('login')



def delete(request, id):
    if request.user.is_authenticated:
        item = Album_Model.objects.get(pk=id)
        item.delete()
        return redirect('album')
    else:
        return redirect('login')
             
