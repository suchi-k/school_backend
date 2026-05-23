from rest_framework import serializers

from .models import Practice, Room, Section, Student, Subject


class RoomSerializer(serializers.ModelSerializer):
    id = serializers.IntegerField(read_only=True)

    class Meta:
        model = Room
        fields = "__all__"

class SubjectSerialzer(serializers.ModelSerializer):
    id = serializers.IntegerField(read_only=True)

    class Meta:
        model = Subject
        fields = "__all__"

class StudentSerialzer(serializers.ModelSerializer):
    id = serializers.IntegerField(read_only=True)
    standard = serializers.SerializerMethodField()

    class Meta:
        model = Student
        fields = "__all__"

    def get_standard(self, obj):
        return str(obj.standard.name) + obj.standard.section.name

class SectionSerializer(serializers.ModelSerializer):
    id = serializers.IntegerField(read_only=True)

    class Meta:
        model = Section
        fields = "__all__"


class PracticeSerializer(serializers.ModelSerializer):

    class Meta:
        model = Practice
        fields = "__all__"