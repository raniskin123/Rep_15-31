from django.contrib.auth.decorators import login_required
from django.http import FileResponse
from django.shortcuts import render, get_object_or_404
from .models import File as UserFile


def index(request):
    files = UserFile.objects.filter(owner=request.user).order_by('-id') if request.user.is_authenticated else []
    return render(request, 'index.html', {'files': files})


@login_required
def download(request, pk):
    # Исправление Broken Access Control: файл ищется только среди файлов текущего владельца.
    file_obj = get_object_or_404(UserFile, pk=pk, owner=request.user)
    return FileResponse(file_obj.content.open('rb'), as_attachment=True, filename=file_obj.content.name.split('/')[-1])
