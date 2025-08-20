import React from 'react';
import ReactDOM from 'react-dom/client';
import { BrowserRouter as Router, Routes, Route } from 'react-router-dom';
import App from './App';
import MeetingList from './components/MeetingList';
import MeetingDetail from './components/MeetingDetail';
import Chat from './components/Chat';
const root = ReactDOM.createRoot(document.getElementById('root'));
root.render(
  <Router>
    <Routes>
      <Route path="/" element={<App />} />
      <Route path="/meetings" element={<MeetingList />} />
      <Route path="/meetings/:id" element={<MeetingDetail />} />
      <Route path="/chat/:agentId" element={<Chat />} />
    </Routes>
  </Router>
);
