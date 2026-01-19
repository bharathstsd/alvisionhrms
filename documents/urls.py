from django.urls import path
from .views import document_list, upload_document

urlpatterns = [
    path("employee/documents/", document_list, name="employee_documents"),
    path("employee/documents/upload/", upload_document, name="upload_document"),
]
