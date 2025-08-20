from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from agents.models import Agent
from .utils import query_llm
from .memory_utils import append_recent, get_recent_messages
class ChatView(APIView):
    def post(self, request):
        agent_id = request.data.get('agent_id')
        messages = request.data.get('messages', [])
        if not agent_id or not isinstance(messages, list):
            return Response({'error': 'agent_id and messages are required'}, status=status.HTTP_400_BAD_REQUEST)
        try:
            agent = Agent.objects.get(id=agent_id)
        except Agent.DoesNotExist:
            return Response({'error':'Agent not found'}, status=status.HTTP_404_NOT_FOUND)
        conversation = [{'role':'system','content': agent.persona}]
        conversation.extend(get_recent_messages(agent))
        conversation.extend(messages)
        response_text = query_llm(agent.model_name, conversation)
        append_recent(agent, messages + [{'role':'assistant','content': response_text}])
        return Response({'response': response_text}, status=status.HTTP_200_OK)
