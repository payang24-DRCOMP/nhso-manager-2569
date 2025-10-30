import React, { useState } from 'react';
import CheckRight from './pages/CheckRight';
import ZeroC from './pages/ZeroC';
import PostAudit from './pages/PostAudit';
import AIChat from './pages/AIChat';

function App() {
  const [active, setActive] = useState('check');

  return (
    <div className="container">
      <h1>NHSO-Manager 2569</h1>
      <div>
        <button onClick={() => setActive('check')}>ตรวจสอบสิทธิ</button>
        <button onClick={() => setActive('zero')}>ZERO C</button>
        <button onClick={() => setActive('audit')}>Post Audit</button>
        <button onClick={() => setActive('ai')}>AI Chat</button>
      </div>
      {active === 'check' && <CheckRight />}
      {active === 'zero' && <ZeroC />}
      {active === 'audit' && <PostAudit />}
      {active === 'ai' && <AIChat />}
    </div>
  );
}

export default App;