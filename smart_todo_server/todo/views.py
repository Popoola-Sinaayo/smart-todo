from django.shortcuts import render
from .models import Tasks, ContextEntries, Categories, UserPreferences
from .serializers import TasksSerializer, ContextEntriesSerializer, CategoriesSerializer, UserPreferencesSerializer, TaskAnalyzerSerializer
from rest_framework import viewsets
from rest_framework.response import Response
from rest_framework.views import APIView
from .aiAnalyzer import call_ai, build_task_analyzer_prompt, build_task_sugestion_prompt
# Create your views here.

class TasksViewSet(viewsets.ModelViewSet):
    queryset = Tasks.objects.all()
    serializer_class = TasksSerializer

class ContextEntriesViewSet(viewsets.ModelViewSet):
    queryset = ContextEntries.objects.all()
    serializer_class = ContextEntriesSerializer

class CategoriesViewSet(viewsets.ModelViewSet):
    queryset = Categories.objects.all()
    serializer_class = CategoriesSerializer

class UserPreferencesViewSet(viewsets.ModelViewSet):
    queryset = UserPreferences.objects.all()
    serializer_class = UserPreferencesSerializer

class TaskAnalyzerView(APIView):
    def post(self, request):
        # task = request.data.get('task')
        # daily_context = request.data.get('daily_context', [])
        # user_prefs = request.data.get('user_prefs', {})
        # current_task_load = request.data.get('current_task_load', {})
        serializer = TaskAnalyzerSerializer(data=request.data)

        if serializer.is_valid():
            title = serializer.validated_data.get('title')
            description = serializer.validated_data.get('description')
            category = serializer.validated_data.get('category')
            print(f"Title: ", title)
            print(f"Description: ", description)
            print(f"Category: ", category)

        context = ContextEntries.objects.all()
        user_prefs = UserPreferences.objects.all()
        mapped_user_prefs = [pref.preferences for pref in user_prefs]
        print(f"Context Entries: ", list(context.values('content', 'source', 'processed_insights')))
        # mapped_user_prefs = {pref.preferences for pref in user_prefs}
        current_task_load = Tasks.objects.all().values("title", "description", "category", "priority_score", "status").last()
        print(f"Current Task Load: ", current_task_load)
        prompt = build_task_analyzer_prompt({"title": title, "description": description, "category": category}, list(context.values('content', 'source', 'processed_insights')), mapped_user_prefs, current_task_load)
        print(prompt)
        data = call_ai(prompt)
        return Response({"message": "AI analysis completed", "data": data}, status=200)

class TaskSuggestionAnalyzerView(APIView):
    def get(self, request):
        tasks = Tasks.objects.all()
        context = ContextEntries.objects.all()
        user_prefs = UserPreferences.objects.all()
        mapped_user_prefs = {pref.preferences for pref in user_prefs}
        current_task_load = Tasks.objects.all().first()  # Assuming we want the first task load for simplicity
        prompt = build_task_sugestion_prompt(tasks, context, mapped_user_prefs, current_task_load)
        data = call_ai(prompt)
        
        return Response({"message": "AI suggestion analysis completed", "data": data}, status=200)