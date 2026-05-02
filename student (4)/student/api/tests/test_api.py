from rest_framework.test import APITestCase
from rest_framework import status
from django.urls import reverse
from django.contrib.auth.models import User

from api.models import Course
from api.serializers import CourseSerializer


class CourseTestCase(APITestCase):
    def setUp(self):
        self.user = User.objects.create(username='toxir',password='123')
        self.course1 = Course.objects.create(name='IT',duration=10)
        self.course2 = Course.objects.create(name='Python',duration=8)
        self.course3 = Course.objects.create(name='Desing',duration=4)

    def test_is_not_authenticated(self):
        url = reverse('course-list')
        response = self.client.get(url)
        self.assertEqual(response.status_code,status.HTTP_403_FORBIDDEN)

    def test_get(self):
        url = reverse('course-list')

        self.client.force_login(self.user)
        response = self.client.get(url)
        self.assertEqual(response.status_code,status.HTTP_200_OK)

        serializer = CourseSerializer([self.course1,self.course2,self.course3],many=True)

        self.assertEqual(response.json(), serializer.data)

    def test_one(self):
        url = reverse('course-detail',kwargs={'pk': self.course1.pk})

        self.client.force_login(self.user)
        response = self.client.get(url)