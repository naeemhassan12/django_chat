from django.shortcuts import render, redirect
from .models import Room, Message

def index(request):
    if request.method == "POST":
        user_id = request.POST.get("user_id")
        request.session["user_id"] = user_id
        return redirect("rooms")
    return render(request, "chat_index.html")

def rooms(request):
    if "user_id" not in request.session:
        return redirect("index")
    rooms = Room.objects.all()
    return render(request, "rooms.html", {"rooms": rooms})

def room(request, room_name):
    if "user_id" not in request.session:
        return redirect("index")
    room, created = Room.objects.get_or_create(name=room_name)
    messages = room.messages.order_by("timestamp")
    return render(request, "chat.html", {"room": room, "messages": messages, "user_id": request.session["user_id"]})
