from django.shortcuts import redirect, render
from django.views.decorators.http import require_POST

# Lưu tạm trong bộ nhớ (mất khi khởi động lại server)
NOTES = [
    {"id": 1, "title": "Note title 1", "content": "Note content 1"},
    {"id": 2, "title": "Note title 2", "content": "Note content 2"},
]
next_id = 3


def index(request):
    global next_id
    errors = {}
    title = content = ""

    if request.method == "POST":
        title = request.POST.get("title", "").strip()
        content = request.POST.get("content", "").strip()
        if not title:
            errors["title"] = "Title không được để trống."
        if not content:
            errors["content"] = "Content không được để trống."
        if not errors:
            NOTES.append({"id": next_id, "title": title, "content": content})
            next_id += 1
            return redirect("index")

    return render(request, "notes/index.html", {
        "notes": NOTES, "errors": errors, "title": title, "content": content,
    })


@require_POST
def delete_note(request, note_id):
    NOTES[:] = [n for n in NOTES if n["id"] != note_id]
    return redirect("index")
