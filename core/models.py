from django.db import models

# Create your models here.

class Subject(models.Model):
    name = models.CharField(max_length=100, blank=False, null=False)

    class Meta:
        db_table = 'subjects'

    def __str__(self):
        return self.name

class Section(models.Model):
    name = models.CharField(max_length=5, blank=False, null=False)

    class Meta:
        db_table = 'sections'

    def __str__(self):
        return self.name


class Room(models.Model):
    number = models.IntegerField(blank=False, null=False)
    floor = models.CharField(max_length=10, blank=False, null=False)

    class Meta:
        db_table = 'rooms'
         
    def __str__(self):
        return str(self.number)


class Standard(models.Model):
    name = models.IntegerField(blank=False, null=False)
    section = models.ForeignKey(Section, on_delete=models.CASCADE)
    room = models.OneToOneField(Room, on_delete=models.CASCADE)
    subjects = models.ManyToManyField(Subject)

    class Meta:
        db_table = 'standard_class'
         
    def __str__(self):
        return str(self.name) + "-" + self.section.name

class Student(models.Model):
    name = models.CharField(max_length=255, blank=False, null=False)
    standard = models.ForeignKey(Standard, on_delete=models.CASCADE)
    age = models.IntegerField()

    class Meta:
        db_table = 'students'
         
    def __str__(self):
        return self.name


class Teacher(models.Model):
    name = models.CharField(max_length=255, blank=False, null=False)
    standard = models.ForeignKey(Standard, on_delete=models.CASCADE)
    subject = models.ForeignKey(Subject, on_delete=models.CASCADE)

    class Meta:
        db_table = 'teachers'
        unique_together = ('standard', 'subject')
         
    def __str__(self):
        return self.name + "-" + str(self.standard) + "-" + self.subject.name

class Practice(models.Model):
    name = models.CharField(max_length=5, blank=False, null=False)
    age = models.IntegerField()

    def __str__(self):
        return self.name