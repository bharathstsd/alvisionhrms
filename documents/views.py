from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from .forms import DocumentForm
from .models import Document
from employees.models import Employee

@login_required
def document_list(request):
    employee = Employee.objects.get(user=request.user)
    documents = Document.objects.filter(employee=employee)

    return render(
        request,
        "employee/documents.html",
        {"documents": documents}
    )


@login_required
def upload_document(request):
    employee = Employee.objects.get(user=request.user)

    if request.method == "POST":
        form = DocumentForm(request.POST, request.FILES)
        if form.is_valid():
            doc = form.save(commit=False)
            doc.employee = employee
            doc.save()
            return redirect("employee_documents")
    else:
        form = DocumentForm()

    return render(
        request,
        "employee/upload_document.html",
        {"form": form}
    )
