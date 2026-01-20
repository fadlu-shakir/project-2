from django.urls import path
from employee.views import * 



urlpatterns=[
path('empdashboard',EmployeeDashboardView.as_view(),name='empdash'),
path('empaddreport',AddReportView.as_view(),name='addreport'),
path('viewreport',ViewReport.as_view(),name='vreport'),
path('dltrep/<int:rid>',DeleteReportView.as_view(),name='dltrep'),
path('editreport/<int:rid>',EditReportView.as_view(),name='edtrep'),
]