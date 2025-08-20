from rest_framework import serializers
from .models import Meeting, Vote, Transcript
from agents.serializers import AgentSerializer
class TranscriptSerializer(serializers.ModelSerializer):
    agent = AgentSerializer(read_only=True)
    class Meta:
        model = Transcript
        fields = ['id','meeting','agent','speaker_role','content','timestamp']
class VoteSerializer(serializers.ModelSerializer):
    class Meta:
        model = Vote
        fields = '__all__'
class MeetingSerializer(serializers.ModelSerializer):
    agents = AgentSerializer(many=True, read_only=True)
    transcripts = TranscriptSerializer(many=True, read_only=True)
    class Meta:
        model = Meeting
        fields = '__all__'
