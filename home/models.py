from django.db import models

# Create your models here.


class Course(models.Model): 

    coursename = models.CharField(max_length=50)

    def __str__(self):
        return self.coursename
    

class Subject(models.Model): 
    
    subjectname = models.CharField(max_length=50)
    course_name = models.ManyToManyField(Course,related_name= 'subjects')

    def __str__(self):
        return self.subjectname


class Student(models.Model):

    name = models.CharField(max_length=50)
    studentid = models.CharField(max_length=50)
    classroom = models.SmallIntegerField()
    course = models.ForeignKey(Course,on_delete=models.CASCADE,related_name = 'students')
    

    def __str__(self):
        return f'{self.name} Student id :{self.studentid}'



class Account(models.Model):

    email = models.EmailField(max_length=254)
    password = models.CharField(max_length=50)

    def __str__(self):
        return self.email
    


