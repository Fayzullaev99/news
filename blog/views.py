from django.contrib.auth import login, logout
from django.contrib.auth.views import LoginView, LogoutView
from django.db.models import Q
from django.shortcuts import render, redirect
from django.urls import reverse_lazy
from django.views.generic import ListView, CreateView
from .forms import SignUpForm, SignInForm, CommentForm
from .models import Article, Comment

# def home(request):
#     articles = Article.objects.all()
#     context = {
#         "articles":articles
#     }
#     return render(request,"blog/index.html",context)

# def signup(request):
#     if request.method == "POST":
#         form = SignUpForm(data=request.POST)
#         if form.is_valid():
#             user = form.save()
#             return redirect("home")
#     else:
#         form = SignUpForm()
#     context = {
#         "form":form
#     }
#     return render(request,"blog/signup.html",context)

# def signin(request):
#     if request.method == "POST":
#         form = SignInForm(data=request.POST)
#         if form.is_valid():
#             user = form.get_user()
#             login(request, user)
#             return redirect("home")
#     else:
#         form = SignInForm()
#     context = {
#         "form":form
#     }
#     return render(request,"blog/signin.html", context)

# def signout(request):
#     logout(request)
#     return redirect("signin")

def category(request,pk):
    articles = Article.objects.filter(category_id=pk)
    context = {
        "articles":articles
    }
    return render(request,"blog/category.html",context)

def detail(request,pk):
    article = Article.objects.get(pk=pk)
    comments = Comment.objects.filter(article=article).order_by('-created_at')
    context = {
        "article":article,
        "comment_form":CommentForm(),
        "comments":comments
    }
    return render(request,"blog/detail.html",context)

def search(request):
    word = request.GET.get("q")
    articles = Article.objects.filter(Q(title__icontains=word))
    context = {
        "articles":articles
    }
    return render(request, "blog/search.html", context)

def add_comment(request,pk):
    form = CommentForm(data=request.POST)
    if form.is_valid():
        comment = form.save(commit=False)
        comment.user = request.user
        comment.article = Article.objects.get(pk=pk)
        comment.save()
    else:
        pass
    return redirect("detail",pk)


class Home(ListView):
    model = Article
    context_object_name = "articles"
    template_name = "blog/index.html"

class Category(Home):
    def get_queryset(self):
        return Article.objects.filter(category_id=self.kwargs['pk'])

class Search(Home):
    def get_queryset(self):
        word = self.request.GET.get("q")
        return Article.objects.filter(Q(title__icontains=word))

class SignUp(CreateView):
    template_name = "blog/signup.html"
    form_class = SignUpForm
    success_url = reverse_lazy("home")

    def form_valid(self, form):
        user = form.save()
        return super().form_valid(form)

class SignIn(LoginView):
    template_name = "blog/signin.html"
    authentication_form = SignInForm

    def get_success_url(self):
        return reverse_lazy("home")

class SignOut(LogoutView):
    next_page = reverse_lazy("signin")