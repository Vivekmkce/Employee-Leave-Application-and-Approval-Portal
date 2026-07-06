from django.urls import path
from . import views

urlpatterns = [
    path('', views.homepage, name='homepage'),
    path('employee_login/', views.employee_login, name='employee_login'),
    path('employeeloginprocess/', views.employeeloginprocess, name='employeeloginprocess'),
    path('employee_login/applyleave/', views.applyleave, name='applyleave'),
    path('applyleaveprocess/', views.applyleaveprocess, name='applyleaveprocess'),
    path('employee_login/dashboard/', views.dashboard, name='dashboard'),
    path('employee_login/showleave/', views.showleave, name='showleave'),
    path('employee_login/searchleave/', views.searchleave, name='searchleave'),
    path('searchleaveprocess/', views.searchleaveprocess, name='searchleaveprocess'),
    path('employee_login/modifyleave/', views.modifyleave, name='modifyleave'),
    path('modifyleaveprocess/', views.modifyleaveprocess, name='modifyleaveprocess'),
    path('employee_login/deleterecords/', views.deleterecords, name='deleterecords'),
    path('deleterecordprocess/', views.deleterecordprocess, name='deleterecordprocess'),
    path('logout/', views.logout_user, name='logout'),
    path('manager_login/', views.manager_login, name='manager_login'),
    path('managerloginprocess/', views.managerloginprocess, name='managerloginprocess'),
    path('manager_login/managerloginprocess/', views.managerloginprocess, name='managerloginprocess_fallback'),
    path('manager_login/dashboard/', views.manager_dashboard, name='manager_dashboard'),
    path('manager_login/pendingleaves/', views.pendingleaves, name='pendingleaves'),
    path('manager_login/approveleave/<int:leave_id>/', views.approveleave, name='approveleave'),
    path('manager_login/rejectleave/<int:leave_id>/', views.rejectleave, name='rejectleave'),
    path('manager_login/approvedleaves/', views.approvedleaves, name='approvedleaves'),
    path('manager_login/rejectedleaves/', views.rejectedleaves, name='rejectedleaves'),
    path('manageradminlogin/', views.manageradminlogin, name='manageradminlogin'),

] 