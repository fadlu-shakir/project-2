from django.urls import path
from manager.views import *
urlpatterns=[
     path('dash',DashboardView.as_view(),name="dashboard"),
    path('addemployee',AddemployeeView.as_view(),name="addemp"),
    path('employeelist',EmployeeListView.as_view(),name="emplist"),
    path('employeedelete/<int:eid>',DeleteEmployeeView.as_view(),name="empdelete"),
    path('editemployee/<int:eid>',EditEmployeeView.as_view(),name="editemp"),
    path('addworks',AddWorkView.as_view(),name="addwork"),
    path('worklist',WorkListView.as_view(),name="wlist"),
    path('deletework/<int:wid>',DeleteworkView.as_view(),name="dltwork"),
    path('editwork/<int:wid>',EditworkView.as_view(),name="editwork")
]