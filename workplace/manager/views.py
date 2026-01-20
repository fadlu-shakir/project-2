from django.shortcuts import render,redirect
from django.views import View
from manager.models import Employee,Works
from manager.forms import workForm

# Create your views here.
def homeView(request):
    return render(request,"home.html")
class HomView(View):
    def get(self,request,*args,**kwargs):
        return render(request,"home.html")
class DashboardView(View):
    def get(self,request,*args,**kwargs):
        return render(request,"Dashboard.html")

class AddemployeeView(View):
    def get(self,request):
        return render(request,"addemp.html")
    def post(self,request,*args,**kwargs):
        nm=request.POST.get('name')
        ag=request.POST.get('age')
        addr=request.POST.get('address')
        ph=request.POST.get('ph')
        Employee.objects.create(ename=nm,eage=ag,eaddress=addr,ephone=ph)
        return redirect('dashboard')
    
class EmployeeListView(View):
    def get(self,request,*args,**kwargs):
        employee=Employee.objects.all()
        return render(request,"employeelist.html",{"data":employee})    
    
class DeleteEmployeeView(View):
    def get(self,request,*args,**kwargs):
       eid=(kwargs.get('eid'))
       qo=Employee.objects.get(id=eid)
       qo.delete()
       return redirect('emplist')


class   EditEmployeeView(View):
    def get(self,request,**kwargs):
        eid=kwargs.get('eid')
        qo=Employee.objects.get(id=eid)  
        return render(request,"editemp.html",{"emp":qo})  
    def post(self,request,**kwargs):
        nm=request.POST.get('name')
        ag=request.POST.get('age')
        addr=request.POST.get('address')
        ph=request.POST.get('ph')
        eid=(kwargs.get('eid'))
        qo=Employee.objects.get(id=eid)
        qo.ename=nm
        qo.eage=ag
        qo.eaddress=addr
        qo.ephone=ph
        qo.save()
        return redirect('emplist')

class AddWorkView(View):
    def get(self,request):
        wform=workForm()
        return render(request,"addworks.html",{'form':wform})
    def post(self,request):
        # print(request.POST)
        # title=request.POST.get('field_title')
        # desc=request.POST.get('field_desc')
        # last_dt=request.POST.get('field_ldate')
        # Works.objects.create(title=title,description=desc,last_date=last_dt)
       form_data=workForm(data=request.POST)
       if form_data.is_valid():
           print(form_data.cleaned_data)
           title=form_data.cleaned_data.get('field_title')
           desc=form_data.cleaned_data.get('field_desc')
           last_dt=form_data.cleaned_data.get('field_ldate')
           Works.objects.create(title=title,description=desc,last_date=last_dt)
           return redirect('dashboard')
       return render(request,"addworks.html",{'form':form_data})


class WorkListView(View):
    def get(self,request):
        Work=Works.objects.all()
        return render(request,"worklist.html",{"data":Work})
    
class DeleteworkView(View):
    def get(self,request,*args,**kwargs):
       wid=(kwargs.get('wid'))
       work=Works.objects.get(id=wid)
       work.delete()
       return redirect('wlist') 


    
class EditworkView(View): 
    def get(self,request,**kwargs):
        wid=kwargs.get('wid')
        work=Works.objects.get(id=wid)
        form=workForm(initial={"field_title":work.title,"field_desc":work.description,"field_ldate":work.last_date})
        return render(request,"editwork.html",{"form":form})
    def post(self,request,**kwargs):   
        wid=kwargs.get("wid")
        work=Works.objects.get(id=wid)
        form_data=workForm(data=request.POST)
        if form_data.is_valid():
            title=form_data.cleaned_data.get('field_title')
            desc=form_data.cleaned_data.get('field_desc')
            last_dt=form_data.cleaned_data.get('field_ldate')
            work.title=title
            work.description=desc
            work.last_date=last_dt
            work.save()
            return redirect('wlist')
        return render(request,"editwork.html",{"form":form_data})
