from django.shortcuts import render,redirect
from django.views import View
from employee.forms import ReportForm
from employee.models import Report
# Create your views here.

class EmployeeDashboardView(View):
    def get(self,request,**kwargs):
        return render(request,"emp_dash.html")
    

class AddReportView(View):
    def get(self,request):
        form=ReportForm()  
        return render(request,"addreport.html",{'form':form})  
    def post(self,request):
        print(request.FILES)
        form_data=ReportForm(data=request.POST,files=request.FILES)
        if form_data.is_valid():
            form_data.save()
            return redirect('empdash')
        return render(request,"addreport.html",{"form":form_data})
    
class ViewReport(View):
    def get(self,request):
         qs=Report.objects.all()
         return render(request,"viewreport.html",{"data":qs})
    

class DeleteReportView(View):
    def get(self,request,**kwargs):
        rid=kwargs.get('rid')  
        report=Report.objects.get(id=rid)
        report.delete() 
        return render (request,"viewreport.html") 


class EditReportView(View):
    def get (self,request,**kwargs):
        rid=kwargs.get('rid')
        report=Report.objects.get(id=rid)
        form=ReportForm(instance=report)
        return render(request,"editreport.html",{"form":form})
    def post(self,request,**kwargs):
        rid=kwargs.get('rid')
        report=Report.objects.get(id=rid)
        form_data=ReportForm(data=request.POST,files=request.FILES,instance=report)
        if form_data.is_valid():
            form_data.save()
            return redirect("vreport")
        return render(request,"editreport.html",{"form":form_data})