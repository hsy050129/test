from django.db import models


class Student(models.Model):
    GENDER_CHOICES = [
        ('男', '男'),
        ('女', '女'),
    ]

    name = models.CharField(max_length=50, verbose_name='姓名')
    gender = models.CharField(max_length=2, choices=GENDER_CHOICES, default='男', verbose_name='性别')
    age = models.PositiveIntegerField(verbose_name='年龄')
    class_name = models.CharField(max_length=50, verbose_name='班级')
    phone = models.CharField(max_length=20, verbose_name='手机号')

    class Meta:
        verbose_name = '学生'
        verbose_name_plural = '学生'
        ordering = ['-id']

    def __str__(self):
        return self.name
