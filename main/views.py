from django.shortcuts import render,redirect
from django.http import HttpResponse
from .models import Todo
from datetime import datetime,timedelta


def all_todos(requests):
    data = Todo.objects.all()

    data = {
        "todo":data
    }
    return render(requests, "index.html", context=data)


def create_todo(requests):
    data =requests.POST

    if requests.POST:
        title = requests.POST.get("title")
        desc = requests.POST.get("desc")
        date = requests.Post.get("date")
        time = requests.POST.get("time")
        status = requests.POST.get("status")

        date = datetime.stptime(date, "%Y-%m-%d")

        time = datetime.strptime(time, "%H:%M")

        date = date+timedelta(hours=time.hour,minutes=time.minute)

        Todo.objects.create(
            title = title,
            desc = desc,
            time = date,
            status = status
        )

    return redirect("/")