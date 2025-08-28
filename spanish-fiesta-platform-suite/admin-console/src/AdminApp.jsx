import React from 'react';
import fiestaLogo from '../../assets/fiesta_logo.png';

function AdminApp() {
  return (
    <div>
      <h1>Spanish Fiesta Admin Console</h1>
      <p>Manage events, users, and content.</p>
      <img src={fiestaLogo} alt="Logo" width={100} />
    </div>
  );
}

export default AdminApp;