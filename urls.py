from django.urls import path, include

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', include('accounts.urls')),
    path('', include('employees.urls')),
    path('', include('attendance.urls')),
    path('', include('documents.urls')),

]
