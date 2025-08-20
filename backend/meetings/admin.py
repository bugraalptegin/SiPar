from django.contrib import admin
from .models import Meeting, Vote, Transcript
admin.site.register(Meeting)
admin.site.register(Vote)
admin.site.register(Transcript)
