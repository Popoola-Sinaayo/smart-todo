from django.urls import path
from .views import TaskAnalyzerView, TaskSuggestionAnalyzerView
# from .views import TasksViewSet, ContextEntriesViewSet, CategoriesViewSet

# urlpatterns = format_suffix_patterns([
#     path('tasks/', TasksViewSet.as_view({'get': 'list', 'post': 'create'}), name='task-list'),
#     path('context-entries/', ContextEntriesViewSet.as_view({'get': 'list', 'post': 'create'}), name='context-entry-list'),
#     path('categories/', CategoriesViewSet.as_view({'get': 'list', 'post': 'create'}), name='category-list'),
# ])

urlpatterns = [
    path("tasks", TaskAnalyzerView.as_view()),
    path("tasks/suggestions", TaskSuggestionAnalyzerView.as_view())
]