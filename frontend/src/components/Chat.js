import React, { useState } from 'react';
import axios from 'axios';
import { useParams } from 'react-router-dom';
export default function Chat({ meetingId, agents }) {
  const { agentId } = useParams();
  const [messages, setMessages] = useState([]);
  const [input, setInput] = useState('');
  const [loading, setLoading] = useState(false);
  const [responses, setResponses] = useState(null);
  const handleSend = () => {
    if (!input) return;
    const newMessage = { role: 'user', content: input };
    const newMessages = [...messages, newMessage];
    setMessages(newMessages);
    setInput('');
    setLoading(true);
    if (meetingId) {
      axios.post(`/api/meetings/${meetingId}/chat/`, {
        agent_id: agentId || 'all',
        messages: newMessages
      }).then(res => {
        setResponses(res.data.results);
        setLoading(false);
      }).catch(err => {
        console.error(err);
        setLoading(false);
      });
    } else if (agentId) {
      axios.post('/api/chat/', {
        agent_id: agentId,
        messages: newMessages
      }).then(res => {
        const idNum = parseInt(agentId);
        const agent = agents && agents.find(a => a.id === idNum);
        setResponses({ [agentId]: { agent_name: agent ? agent.name : 'Agent', response: res.data.response } });
        setLoading(false);
      }).catch(err => {
        console.error(err);
        setLoading(false);
      });
    }
  };
  return (
    <div className="mt-4">
      {messages.map((msg, idx) => (
        <div key={idx}><strong>{msg.role}</strong>: {msg.content}</div>
      ))}
      {responses && Object.values(responses).map(res => (
        <div key={res.agent_name}>
          <strong>{res.agent_name}</strong>: {res.response}
        </div>
      ))}
      <div className="input-group mt-2">
        <input className="form-control" value={input} onChange={e => setInput(e.target.value)} placeholder="Type a message..." />
        <button className="btn btn-primary" onClick={handleSend} disabled={loading}>Send</button>
      </div>
    </div>
  );
}
