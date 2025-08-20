import React, { useEffect, useState } from 'react';
import axios from 'axios';
import { Link } from 'react-router-dom';
export default function MeetingList() {
  const [meetings, setMeetings] = useState([]);
  useEffect(() => {
    axios.get('/api/meetings/')
      .then(res => setMeetings(res.data))
      .catch(err => console.error(err));
  }, []);
  return (
    <div className="container mt-4">
      <h2>Meetings</h2>
      <ul className="list-group">
        {meetings.map(m => (
          <li className="list-group-item" key={m.id}>
            <Link to={`/meetings/${m.id}`}>{m.title}</Link>
          </li>
        ))}
      </ul>
    </div>
  );
}
