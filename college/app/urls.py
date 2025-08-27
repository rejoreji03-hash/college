from django.urls import path
from .import views
urlpatterns = [
    path('',views.loginpage,name='loginpage'),
    path('loginfun',views.loginfun,name='loginfun'),
    path('adddetails',views.adddetails,name='adddetails'),
    path('teacherform',views.teacherform,name='teacherform'),
    path('userhome',views.userhome,name='userhome'),
    path('adminhome',views.adminhome,name='adminhome'),
    path('navbar',views.navbar,name='navbar'),
    path('coursepage',views.coursepage,name='coursepage'),
    path('add_course',views.add_course,name='add_course'),
    path('studentpage',views.Studentpage,name='studentpage'),
    path('add_student',views.add_student,name='add_student'),
    path('studentdetails',views.studentdetails,name='studentdetails'),
    path('uptstudent/<int:st>',views.uptstudent,name='uptstudent'),
    path('edit_student/<int:st>',views.edit_student,name='edit_student'),
    path('delstudent/<int:st>',views.delstudent,name='delstudent'),
    path('teacherdetails',views.teacherdetails,name='teacherdetails'),
    path('logoutfun',views.logoutfun,name='logoutfun'),
    path('uptteacher/', views.uptteacher, name='uptteacher'),
    path('edit_teacher/<int:pk>/', views.edit_teacher, name='edit_teacher'),
    path('viewteacher/', views.viewteacher, name='viewteacher'),
    path('deleteacher/<int:tid>',views.deleteteacher,name='deleteteacher')
]

