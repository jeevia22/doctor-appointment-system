from django.db import models
class Userdata(models.Model):
    email=models.CharField(max_length=100)
    password=models.CharField(max_length=100)
    
    def __str__(self):
        return self.email

class Doctorinfo(models.Model):
    doc_name=models.CharField(max_length=100)
    doc_img=models.ImageField(upload_to='doctor/')
    doc_sp=models.CharField(max_length=100)

    def __str__(self):
        return self.doc_name

class Doc_reg(models.Model):
    doc_na=models.CharField(max_length=100)
    na1=models.CharField(max_length=100)
    age1=models.CharField(max_length=100)
    gender1=models.CharField(max_length=100)
    contact1=models.CharField(max_length=100)
    date1=models.DateField()
    problem1=models.CharField(max_length=100)
# Create your models here.
