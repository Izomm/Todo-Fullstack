from django.shortcuts import render
from .models import Task, Prompt
from .forms import loginForm, promptForm
from django.contrib.auth import authenticate, login, get_user_model, logout
from django.http import HttpResponse, JsonResponse
from django.contrib.auth import get_user_model
from django.contrib.auth.hashers import check_password
from django.shortcuts import redirect

from django.contrib.auth.decorators import login_required
from django.views.decorators.cache import never_cache

from decouple import config
import json

import nh3

import requests

User = get_user_model()

import google.generativeai as genai

# Create your views here.

def landing(request):
    return render(request, 'todo/landing.html', {})
    
         


@never_cache
@login_required
def discover(request):
    user = request.user

    from .utils import randomIds
    #Initially converted to sets to remove duplicate entries
    #Converting back to list to be able to index
    idlist = list(randomIds(Task.objects.all().count()))
    print(idlist)
    print(idlist[2])


    # tasks = Task.objects.filter(id__in=idlist)
    tasks = Task.objects.order_by('?')[:5] 

    print([x.id for x in tasks])

    promptform = promptForm()

    return render(request, 'todo/discover.html', {'tasks':tasks, 'promptform':promptForm, 'name':request.user.username})

@login_required
def mytasks(request):
    user = request.user
    tasks = Task.objects.filter(user = user)
    return render(request, 'todo/mytasks.html', {'tasks':tasks, 'name':request.user.username, 'promptform':promptForm,})


def add(request):
    # if request.method == 'POST':
    #     return(request, 'todo/add.html')
    
    return render(request, 'todo/add.html', {})

@never_cache
def userlogin(request):
    # if request.method == 'POST':
    #     return(request, 'todo/add.html')
    form = loginForm()


    if request.method == 'POST':
      
            form = loginForm(request.POST)
            if form.is_valid():
                    cd = form.cleaned_data
                    print(cd )
                    user = authenticate(
                        request, username=cd['username'],
                        password = cd['password']
                    )
                    if user is not None:
                        login(request, user)
                        return redirect('mytasks')
                        # return HttpResponse('Authenticated successfully')
                    else:
                        return HttpResponse('Incorrect user details')
                    
        
    if request.user.is_authenticated:
        return redirect('home')
    return render(request, 'auth/login.html', {'form':form})

def userManualLogin(request):
    # if request.method == 'POST':
    #     return(request, 'todo/add.html')
    form = loginForm()

    if request.method == 'POST':
        try:
            form = loginForm(request.POST)

            username = nh3.clean(request.POST['username']) 
            password = request.POST['password']

            
            
            if username and password is not None:
                    user =  User.objects.get(username=username)

                    if check_password(password, user.password):
                        return HttpResponse('Authenticated successfully')
                    else:
                        return HttpResponse('Incorrect password')
    
                    
        except:
           return HttpResponse('User doesnt exist')
        
    return render(request, 'auth/login.html', {'form':form})



   
def userlogout(request):
     logout(request)
     return redirect('login')
     
def signup(request):
    # if request.method == 'POST':
    #     return(request, 'todo/add.html')

    return render(request, 'auth/signup.html',{})



model = genai.GenerativeModel('gemini-2.0-flash-lite')


def genai(request):


    if request.method == 'POST':
        data = json.loads(request.body)
        prompt_text = data.get('prompt')
        # print('POST data:', request.POST)
        # print('Body:', request.body)
        # print('Content type:', request.content_type)

        prompt_object = Prompt.objects.create(user=request.user, prompt=prompt_text)

        # body = json.loads(request.body)
        # prompt_text = body.get('prompt')

        print(data)

        cleaned_prompt = f"""
                        {prompt_text}

                        Respond ONLY in this JSON format, no extra text:
                        {{"tasks": ["task 1", "task 2", "task 3"]}}
                        """

        try:
            response = requests.post(
                'https://api.groq.com/openai/v1/chat/completions',
                headers={
                    'Authorization': config('GROQ_API_KEY'),
                    'Content-Type': 'application/json'
                },
                json={
                    'model': 'llama-3.1-8b-instant',
                    'messages': [{'role': 'user', 'content':cleaned_prompt}]
                }
            )

            data = response.json()
            if 'error' in data:
                print('Groq error:', data['error']['message'])
            else:
                ai_response = data['choices'][0]['message']['content']
                #Helps convert the str to an actual dic
                parsed = json.loads(ai_response) 
                
                tasks =parsed['tasks']

                
                # print( f' {parsed} parsed')
                # print(f'{tasks}tasks')

            return JsonResponse({
                'response': tasks,
                'id':prompt_object.id
            })
        except:
             return JsonResponse({
                'response': 'error'
            })



    return HttpResponse('This page is suppoed to b an Api for post request dummy')

@login_required
def acceptTask(request):
    if request.method == 'POST':
        data = json.loads(request.body)
        print('dataaa')
        task = data.get('task')
        prompt = Prompt.objects.get(id=data.get('id'))
        print(f'promptyyy {prompt}')
        usertask = Task(user=request.user,prompt=prompt, task= task)
       
        usertask.save()

        return JsonResponse({'response':'Succesfully submitted'})
    else:
        return JsonResponse('POST Dummy')

@login_required      
def deleteTask(request):
    if request.method == 'POST':
        print('success')
        data = json.loads(request.body)
        id = data.get('id')
        task = Task.objects.get(id = id)
        task.delete()
        
        return JsonResponse({'response':'Succesfully Deleted'}, status=200)
    return JsonResponse({'error': 'method not allowed'}, status=405)
