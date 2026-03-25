from django.shortcuts import render, HttpResponse, get_object_or_404
from .models import Member
from django.shortcuts import redirect
from .forms import MemberForm

# Create your views here.
def home(request):
    if request.method == 'POST':
        form = MemberForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('home')
    else:
        form = MemberForm()
    all_members = Member.objects.all
    #return HttpResponse("This is home page")
    return render(request, 'home.html',{'form':form, 'all':all_members})
def about(request):
    return HttpResponse("This is about page")
def contact(request):
    return HttpResponse("This is contact page")
def delete(request, id):
    member = Member.objects.get(id=id)
    member.delete()
    return redirect('home')
def update_member(request,id):
    member = get_object_or_404(Member,id=id)

    if request.method == 'POST':
        form = MemberForm(request.POST, instance=member)
        if form.is_valid():
            form.save()
            return redirect('home')
    else:
        form = MemberForm(instance=member)

    return render(request,'update.html',{'form':form})