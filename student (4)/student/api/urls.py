from rest_framework.routers import SimpleRouter, DefaultRouter

from .views import StudentViewSet, CourseViewSet, BookViewSet

router = DefaultRouter()
router.register('students', StudentViewSet, basename='student')
router.register('courses', CourseViewSet)
router.register('books', BookViewSet)

urlpatterns = router.urls
