
import { BrowserRouter, Routes, Route } from 'react-router-dom'

import Sidebar from './components/Sidebar'
import Dashboard from './pages/Dashboard'
import Chat from './pages/Chat'
import Tickets from './pages/Tickets'
import Customers from './pages/Customers'
import KnowledgeBase from './pages/KnowledgeBase'
import Analytics from './pages/Analytics'
import Settings from './pages/Settings'

function PlaceholderPage({ title, description }) {
  return (
    <main className="main-content">
      <header className="topbar">
        <div>
          <h1>{title}</h1>
          <p>{description}</p>
        </div>
      </header>

      <section className="dashboard-content">
        <div className="tickets-section">
          <h2>{title} Page</h2>
          <p>This page will be developed in the next steps.</p>
        </div>
      </section>
    </main>
  )
}

function App() {
  return (
    <BrowserRouter>
      <div className="app-layout">
        <Sidebar />

        <Routes>
          <Route path="/" element={<Dashboard />} />

          <Route path="/chat" element={<Chat />} />

         <Route path="/tickets" element={<Tickets />} />

         <Route path="/customers" element={<Customers />} />

          <Route path="/knowledge-base" element={<KnowledgeBase />} />

          <Route path="/analytics" element={<Analytics />} />

          <Route path="/settings" element={<Settings />} />
          
        </Routes>
      </div>
    </BrowserRouter>
  )
}

export default App
