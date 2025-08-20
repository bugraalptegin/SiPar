from rest_framework import serializers
from .models import Agent, Faction, Ideology
class FactionSerializer(serializers.ModelSerializer):
    class Meta:
        model = Faction
        fields = '__all__'
class IdeologySerializer(serializers.ModelSerializer):
    class Meta:
        model = Ideology
        fields = '__all__'
class AgentSerializer(serializers.ModelSerializer):
    faction = FactionSerializer(read_only=True)
    ideology = IdeologySerializer(read_only=True)
    class Meta:
        model = Agent
        fields = '__all__'
