import React from 'react';
import ChatWidget from './ChatWidget';

function App() {
  return (
    <div className="App">
      <h1>ERP System with Smart Assistant</h1>
      
      {/* Main ERP Content */}
      <main>
        <p>Your ERP application content goes here...</p>
      </main>

      {/* Chat Widget */}
      <ChatWidget 
        apiUrl="http://localhost:8000"
        title="ERP Smart Assistant"
        placeholder="Hỏi tôi về hệ thống..."
      />
    </div>
  );
}

export default App;
