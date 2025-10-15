from django.http import HttpResponse
from django.shortcuts import get_object_or_404
from .models import Question

def index(request):
    return HttpResponse("Olá!. Bem vindo ao meu primeiro app")

def detail(request, question_id):
    question = get_object__or_404(Question, pk=question_id)
    return HttpResponse("Você está vendo: {question.quesrion_text}")