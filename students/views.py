from django.shortcuts import render, redirect, get_object_or_404
from django.urls import reverse
from .models import Student


def home(request):
    total = Student.objects.count()
    male_count = Student.objects.filter(gender='男').count()
    female_count = Student.objects.filter(gender='女').count()
    class_count = Student.objects.values('class_name').distinct().count()
    return render(request, 'students/home.html', {
        'total_students': total,
        'male_count': male_count,
        'female_count': female_count,
        'class_count': class_count,
    })


def student_list(request):
    students = Student.objects.all()
    return render(request, 'students/student_list.html', {'students': students})


def student_detail(request, pk):
    student = get_object_or_404(Student, pk=pk)
    return render(request, 'students/student_detail.html', {'student': student})


def student_create(request):
    if request.method == 'POST':
        student = Student(
            name=request.POST.get('name'),
            gender=request.POST.get('gender'),
            age=request.POST.get('age'),
            class_name=request.POST.get('class_name'),
            phone=request.POST.get('phone'),
        )
        student.save()
        return redirect(reverse('student_list'))
    return render(request, 'students/student_form.html')


def student_update(request, pk):
    student = get_object_or_404(Student, pk=pk)
    if request.method == 'POST':
        student.name = request.POST.get('name')
        student.gender = request.POST.get('gender')
        student.age = request.POST.get('age')
        student.class_name = request.POST.get('class_name')
        student.phone = request.POST.get('phone')
        student.save()
        return redirect(reverse('student_list'))
    return render(request, 'students/student_form.html', {'student': student})


def student_delete(request, pk):
    student = get_object_or_404(Student, pk=pk)
    if request.method == 'POST':
        student.delete()
        return redirect(reverse('student_list'))
    return render(request, 'students/student_confirm_delete.html', {'student': student})
