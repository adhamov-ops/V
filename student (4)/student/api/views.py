from rest_framework.viewsets import ModelViewSet
from rest_framework.permissions import IsAuthenticated

from .serializers import StudentSerializer, CourseSerializer, CourseSerializerForDetail, BookSerializer
from .models import Student, Course, Book


class CourseViewSet(ModelViewSet):
    queryset = Course.objects.all().prefetch_related('students')
    permission_classes = [IsAuthenticated]

    def get_serializer_class(self):
        if self.kwargs.get('pk'):
            return CourseSerializerForDetail
        else:
            return CourseSerializer


class StudentViewSet(ModelViewSet):
    # queryset = Student.objects.all().prefetch_related('course').select_related('book').only('id', 'first_name', 'course', 'book')
    queryset = Student.objects.all().prefetch_related('course').select_related('book').defer('last_name', 'age')
    serializer_class = StudentSerializer


class BookViewSet(ModelViewSet):
    queryset = Book.objects.all()
    serializer_class = BookSerializer


























# class StudentListCreateView(ListCreateAPIView):
#     # queryset = Student.objects.all()
#     serializer_class = StudentSerializer
#
#     def get_queryset(self):
#         return Student.objects.all()
#
#     def get_serializer_class(self):
#         if self.request.user.is_staff:
#             return StudentAdminSerializer
#         else:
#             return StudentSerializer
#
#
# class StudentDetailUpdateDeleteAPIView(RetrieveUpdateDestroyAPIView):
#     queryset = Student.objects.all()
#     serializer_class = StudentSerializer
#     lookup_url_kwarg = 'student_id'
#
#     def get_object(self):
#         student = self.queryset.get(pk=self.kwargs['student_id'])
#         return student
#






# class StudentView(APIView):
#     def get_student(self, pk):
#         student = Student.objects.filter(pk=pk).first()
#
#         if not student:
#             raise NotFound(detail="Student topilmadi.")
#
#         return student
#
#     def get(self, request: Request, pk=None):
#         if pk:
#             student = self.get_student(pk)
#
#             serializer = StudentSerializer(student)
#
#             return Response(serializer.data)
#
#         students = Student.objects.all()
#
#         serializer = StudentSerializer(students, many=True)
#         return Response(serializer.data)
#
#     def post(self, request: Request):
#         serializer = StudentSerializer(data=request.data)
#
#         serializer.is_valid(raise_exception=True)
#         serializer.save()
#
#         return Response({'message': "Ma'lumot saqlandi."})
#
#     def put(self, request: Request, pk):
#         student = self.get_student(pk)
#
#         serializer = StudentSerializer(instance=student, data=request.data)
#         serializer.is_valid(raise_exception=True)
#         serializer.save()
#
#         return Response({'message': "Ma'lumotlar yangilandi."})
#
#     def patch(self, request: Request, pk):
#         student = self.get_student(pk)
#
#         serializer = StudentSerializer(instance=student, data=request.data, partial=True)
#         serializer.is_valid(raise_exception=True)
#         serializer.save()
#
#         return Response({'message': "Ma'lumotlar yangilandi."})
#
#     def delete(self, request: Request, pk):
#         student = self.get_student(pk)
#
#         student.delete()
#
#         return Response({'message': "Ma'lumotlar o'chirildi."})