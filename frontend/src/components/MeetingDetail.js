import React, { useEffect, useState } from 'react';
import axios from 'axios';
import { useParams } from 'react-router-dom';
import Chat from './Chat';
export default function MeetingDetail() {
  const { id } = useParams();
  const [meeting, setMeeting] = useState(null);
  useEffect(() => {
    axios.get(`/api/meetings/${id}/`)
      .then(res => setMeeting(res.data))
      .catch(err => console.error(err));
  }, [id]);
  if (!meeting) return <div className="container">Loading...</div>;
  return (
    <div className="container mt-4">
      <h2>{meeting.title}</h2>
      <p>{meeting.description}</p>
      <Chat meetingId={id} agents={meeting.agents} />
      <h3>Transcripts</h3>
      <ul className="list-group">
        {meeting.transcripts.map(t => (
          <li key={t.id} className="list-group-item">
            <strong>{t.agent ? t.agent.name : t.speaker_role}</strong>: {t.content}
          </li>
        ))}
      </ul>
    </div>
  );
}
