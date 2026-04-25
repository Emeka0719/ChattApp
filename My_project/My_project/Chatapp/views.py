from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required
from rest_framework import generics
from rest_framework.decorators import api_view
from rest_framework.response import Response
from rest_framework import status
from django.contrib.auth import get_user_model


from .forms import SignUpForm, LoginForm
from .serializers import UserSerializer
from .models import Message

User = get_user_model()


def home(request):
    return render(request, "Chatapp/home.html")


def signup_view(request):
    if request.method == "POST":
        form = SignUpForm(request.POST, request.FILES)
        if form.is_valid():
            user = form.save()
            login(request, user)
            return redirect("dashboard")  
    else:
        form = SignUpForm()
    return render(request, "Chatapp/signup.html", {"form": form})


def login_view(request):
    if request.method == "POST":
        form = LoginForm(request, data=request.POST)
        if form.is_valid():
            user = form.get_user()
            login(request, user)
            return redirect("dashboard") 
    else:
        form = LoginForm()
    return render(request, "Chatapp/login.html", {"form": form})


def logout_view(request):
    logout(request)
    return redirect("home")


@login_required(login_url="login")
def dashboard(request):
    return render(request, "Chatapp/dashboard.html")  


@login_required(login_url="login")
def chat_view(request):
    messages = Message.objects.all().order_by("timestamp")
    return render(request, "Chatapp/chat.html", {"messages": messages})



class UserListCreateView(generics.ListCreateAPIView):
    queryset = User.objects.all()
    serializer_class = UserSerializer

@api_view(["GET", "POST"])
def UserListCreateView(request):

    if request.method == "GET":
        users = User.objects.all()
        serializer = UserSerializer(users, many=True)
        return Response(serializer.data, status=status.HTTP_200_OK)

    if request.method == "POST":
        data = request.data.copy()
        
        # Handle password manually since your serializer doesn't include it
        password = data.pop("password", None)

        serializer = UserSerializer(data=data)

        if serializer.is_valid():
            user = serializer.save()

            # If a password was included, hash it
            if password:
                user.set_password(password)
                user.save()

            return Response(serializer.data, status=status.HTTP_201_CREATED)

        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
