import React from 'react';
import { Link } from 'react-router-dom';
export default function App() {
  return (
    <div className="container mt-4">
      <h1>AI Parliament Dashboard</h1>
      <ul>
        <li><Link to="/meetings">Meetings</Link></li>
      </ul>
    </div>
  );
}
