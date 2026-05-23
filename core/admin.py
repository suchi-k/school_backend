from django.contrib import admin
from .models import Practice, Standard, Student, Teacher, Subject, Room, Section

# Register your models here.
admin.site.register(Standard)
admin.site.register(Student)
admin.site.register(Teacher)
admin.site.register(Subject)
admin.site.register(Room)
admin.site.register(Section)
admin.site.register(Practice)

