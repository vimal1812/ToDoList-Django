from django.shortcuts import render,redirect
from django.contrib.auth.models import User
from todoList import models
from todoList.models import TODOO
from django.contrib.auth import login,logout,authenticate
from django.contrib.auth.decorators import login_required

def signup(request):
    if request.method=='POST':
        name=request.POST.get('fnm')
        mail_id=request.POST.get('email')
        pwd=request.POST.get('pwd')
        my_user=User.objects.create_user(username=name,email=mail_id,password=pwd)
        my_user.save()
        return redirect('/login')
    return render(request,"signup.html")
    

def login_view(request):
    if request.method=='POST':
        name=request.POST.get('fnm')
        pwd=request.POST.get('pwd')
        user=authenticate(request,username=name,password=pwd)
        if user is not None:
            login(request,user)
            return redirect('/todo')
        else:
            return redirect ('/login')
    return render(request,"login.html")

@login_required(login_url='/login')
def todo(request):
    if request.method=='POST':
        title=request.POST.get('title')
        obj=models.TODOO(title=title,user=request.user)
        obj.save()
        user=request.user
        res=models.TODOO.objects.filter(user=request.user).order_by('-date')
        return redirect ('/todo',{'res':res})
    
    res=models.TODOO.objects.filter(user=request.user).order_by('-date')
    return render (request, 'todo.html',{'res':res})

@login_required(login_url='/login')
def delete_todo(request,srno):
    print(srno)
    obj=models.TODOO.objects.get(srno=srno)
    obj.delete()
    return redirect('/todo')

@login_required(login_url='/login')
def edit_todo(request, srno):
    if request.method == 'POST':
        title = request.POST.get('title')
        print(title)
        obj = models.TODOO.objects.get(srno=srno)
        obj.title = title
        obj.save()
        return redirect('/todo')

    obj = models.TODOO.objects.get(srno=srno)
    return render(request, 'edit_todo.html', {'obj': obj})





def signout(request):
    logout(request)
    return redirect('/login')