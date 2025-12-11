from django.db import models
import datetime

class students(models.Model):
    name = models.CharField(max_length=100) 
    age = models.IntegerField()
    grade = models.CharField(max_length=10) 

    def __str__(self):
        return self.name
    
    class Meta:
        db_table = 'students'   

class courses(models.Model):
    title = models.CharField(max_length=200) 
    description = models.TextField() 

    def __str__(self):
        return self.title
    
    class Meta:
        db_table = 'courses'


class attendance(models.Model):
    student = models.ForeignKey(students, on_delete=models.CASCADE)
    date = models.DateField(default=datetime.date.today)
    # allow null so "не отмечен" / unknown state is possible
    present = models.BooleanField(null=True, default=None)

    def __str__(self):
        return f"{self.student} - {self.date} - {'Пришел' if self.present else 'Не пришел'}"

    class Meta:
        db_table = 'attendance'
        verbose_name = 'Посещаемость'
        verbose_name_plural = 'Посещаемости'