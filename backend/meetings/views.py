from rest_framework import viewsets, status
from rest_framework.decorators import action
from rest_framework.response import Response
from .models import Meeting, Vote, Transcript
from .serializers import MeetingSerializer, VoteSerializer, TranscriptSerializer
from agents.models import Agent
from chat.utils import query_llm
from chat.memory_utils import append_recent, get_recent_messages
class MeetingViewSet(viewsets.ModelViewSet):
    queryset = Meeting.objects.all().order_by('-date')
    serializer_class = MeetingSerializer
    @action(detail=True, methods=['post'])
    def vote(self, request, pk=None):
        meeting = self.get_object()
        serializer = VoteSerializer(data=request.data)
        if serializer.is_valid():
            vote = serializer.save(meeting=meeting)
            return Response(VoteSerializer(vote).data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
    @action(detail=True, methods=['post'])
    def chat(self, request, pk=None):
        meeting = self.get_object()
        agent_id = request.data.get('agent_id')
        messages = request.data.get('messages', [])
        if not isinstance(messages, list):
            return Response({'error':'messages must be a list'}, status=status.HTTP_400_BAD_REQUEST)
        if agent_id == 'all':
            agents = meeting.agents.all()
        else:
            agents = meeting.agents.filter(id=agent_id)
        if not agents.exists():
            return Response({'error':'Agent not found in this meeting'}, status=status.HTTP_404_NOT_FOUND)
        results = {}
        for agent in agents:
            conversation = [{'role':'system','content': agent.persona}]
            conversation.extend(get_recent_messages(agent))
            conversation.extend(messages)
            response_text = query_llm(agent.model_name, conversation)
            # save transcripts
            for msg in messages:
                Transcript.objects.create(meeting=meeting, agent=None, speaker_role='user', content=msg.get('content'))
            Transcript.objects.create(meeting=meeting, agent=agent, speaker_role='assistant', content=response_text)
            append_recent(agent, messages + [{'role':'assistant','content': response_text}])
            results[agent.id] = {'agent_name': agent.name,'response': response_text}
        return Response({'results': results}, status=status.HTTP_200_OK)
