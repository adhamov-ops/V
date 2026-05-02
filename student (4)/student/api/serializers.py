from importlib import reload

from rest_framework import serializers

from .models import Student, Course, Book


class CourseSerializer(serializers.ModelSerializer):
    class Meta:
        model = Course
        fields = '__all__'


class StudentSerializer(serializers.ModelSerializer):
    courses = CourseSerializer(many=True, read_only=True)
    book_name = serializers.CharField(source='book.name', default=None, read_only=True)

    class Meta:
        model = Student
        fields = ('id', 'first_name', 'course', 'book_name', 'courses')


class StudentSerializerForCourseDetail(serializers.ModelSerializer):
    class Meta:
        model = Student
        exclude = ['course']


class CourseSerializerForDetail(serializers.ModelSerializer):
    students = StudentSerializerForCourseDetail(many=True, read_only=True)

    class Meta:
        model = Course
        fields = '__all__'


class BookSerializer(serializers.ModelSerializer):
    class Meta:
        model = Book
        fields = '__all__'


# class StudentSerializerForCourse(serializers.ModelSerializer):
#     class Meta:
#         model = Student
#         fields = ('id', 'first_name', 'last_name', 'age')
#         read_only_fields = ('id',)
#
#     def validate_first_name(self, value):
#         if not value.istitle():
#             raise serializers.ValidationError(
#                 "Ismni bosh harfi kattada bo'lishi kerak.")
#
#         if not value.isalpha():
#             raise serializers.ValidationError("Ismni faqat harflardan tashkil topgan bo'lishi kerak.")
#
#         return value
#
#     def validate_last_name(self, value):
#         if not value.istitle():
#             raise serializers.ValidationError(
#                 "Familiyani bosh harfi kattada bo'lishi kerak.")
#
#         if not value.isalpha():
#             raise serializers.ValidationError("Familiya faqat harflardan tashkil topgan bo'lishi kerak.")
#
#         return value
#
#     def validate_age(self, value):
#         if not value > 15 and value < 100:
#             raise serializers.ValidationError("Yosh 15 dan katta bo'lishi va 100 dan kichik bo'lishi kerak.")
#
#         return value
#
#
# class CourseSerializer(serializers.ModelSerializer):
#     # students = serializers.StringRelatedField(many=True)
#     # students = serializers.PrimaryKeyRelatedField(many=True, read_only=True)
#     # students = serializers.HyperlinkedRelatedField(many=True, read_only=True,
#     #                                                view_name='student-detail')
#     # students = serializers.SlugRelatedField(many=True, read_only=True, slug_field='first_name')
#     # url = serializers.HyperlinkedIdentityField(view_name='course-detail')
#
#     students = StudentSerializerForCourse(many=True)
#
#     class Meta:
#         model = Course
#         fields = ['id', 'name', 'duration', 'students']
#
#     def create(self, validated_data):
#         students = validated_data.pop("students")
#         course = Course.objects.create(**validated_data)
#         students_list = []
#         for student in students:
#             students_list.append(Student(**student, course=course))
#         Student.objects.bulk_create(students_list)
#         return course
#
#
# class StudentSerializer(serializers.ModelSerializer):
#     course_name = serializers.CharField(source='course')
#
#     class Meta:
#         model = Student
#         fields = ('id', 'first_name', 'last_name', 'course_name', 'course')
#         read_only_fields = ('id',)


