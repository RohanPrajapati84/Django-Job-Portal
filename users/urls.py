from django.urls import path
from . import views

urlpatterns=[
    path("",views.home),
    path("register/",views.register,name='register'),
    path("login/",views.login,name="login"),
    path("dashboard/",views.dashboard,name="dashboard"),
    path("logout/",views.logout,name="logout"),
    path("post-job/",views.post_job,name="post_job"),
    path("jobs/",views.job_list,name="job_list"),
    path("jobs/<int:job_id>/",views.job_detail,name="job_detail"),
    path("apply/<int:job_id>/",views.apply_job,name="apply_job"),
    path("my-applications/",views.my_applications,name="my_applications"),
    path("edit-job/<int:job_id>/", views.edit_job, name="edit_job"),
    path("delete-job/<int:job_id>/", views.delete_job, name="delete_job"),
  
]