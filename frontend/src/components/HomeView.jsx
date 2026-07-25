import React from 'react';

export default function HomeView() {
  return (
    <div style={{ textAlign: 'center', marginTop: '50px', padding: '20px' }}>
      <h2>Welcome to the Football App</h2>
      <p>Today's matches and news will be displayed here in the future...</p>
      
      {/* Placeholder for future layout similar to FotMob */}
      <div style={{ 
        marginTop: '40px', 
        padding: '20px', 
        border: '1px dashed #ccc', 
        borderRadius: '8px',
        display: 'inline-block'
      }}>
        <p><em>[ Match Schedule Component will go here ]</em></p>
      </div>
    </div>
  );
}