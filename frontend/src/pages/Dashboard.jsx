
import {
  Search,
  Bell,
  MessageSquare,
  CheckCircle,
  Clock,
  AlertCircle,
  ArrowUpRight,
  MoreHorizontal,
  Bot,
} from 'lucide-react'


import '../App.css'

const statistics = [
  {
    title: 'Total Conversations',
    value: '1,284',
    change: '+12.5%',
    description: 'from last month',
    icon: MessageSquare,
    color: 'blue',
  },
  {
    title: 'Resolved Tickets',
    value: '856',
    change: '+8.2%',
    description: 'from last month',
    icon: CheckCircle,
    color: 'green',
  },
  {
    title: 'Pending Tickets',
    value: '128',
    change: '-3.4%',
    description: 'from last month',
    icon: Clock,
    color: 'orange',
  },
  {
    title: 'Escalated Tickets',
    value: '24',
    change: '+2.1%',
    description: 'from last month',
    icon: AlertCircle,
    color: 'red',
  },
]

const tickets = [
  {
    id: '#TK-1024',
    customer: 'Rahul Sharma',
    issue: 'Order delivery delayed',
    agent: 'Order Agent',
    priority: 'High',
    status: 'Pending',
  },
  {
    id: '#TK-1023',
    customer: 'Priya Verma',
    issue: 'Refund request',
    agent: 'Refund Agent',
    priority: 'Medium',
    status: 'Resolved',
  },
  {
    id: '#TK-1022',
    customer: 'Amit Kumar',
    issue: 'Product information',
    agent: 'Product Agent',
    priority: 'Low',
    status: 'Resolved',
  },
  {
    id: '#TK-1021',
    customer: 'Neha Singh',
    issue: 'Damaged product complaint',
    agent: 'Human Support',
    priority: 'High',
    status: 'Escalated',
  },
]

function App() {
return (
  <main className="main-content">
        <header className="topbar">
          <div>
            <h1>Dashboard</h1>
            <p>Welcome back! Here's your support overview.</p>
          </div>

          <div className="topbar-actions">
            <div className="search-box">
              <Search size={18} />
              <input
                type="text"
                placeholder="Search anything..."
              />
            </div>

            <button className="notification-button">
              <Bell size={20} />
              <span className="notification-dot"></span>
            </button>

            <div className="top-avatar">AJ</div>
          </div>
        </header>

        <section className="dashboard-content">
          <div className="welcome-banner">
            <div>
              <span className="banner-label">
                <Bot size={16} /> AI SUPPORT OVERVIEW
              </span>
              <h2>Your customer support at a glance</h2>
              <p>
                Monitor conversations, tickets and AI agent performance.
              </p>
            </div>
            <Bot className="banner-icon" size={75} />
          </div>

          <section className="stats-grid">
            {statistics.map((stat) => {
              const Icon = stat.icon

              return (
                <div className="stat-card" key={stat.title}>
                  <div className="stat-top">
                    <div className={`stat-icon ${stat.color}`}>
                      <Icon size={21} />
                    </div>
                    <MoreHorizontal size={21} className="more-icon" />
                  </div>

                  <p className="stat-title">{stat.title}</p>

                  <div className="stat-bottom">
                    <h3>{stat.value}</h3>
                    <span className="stat-change">
                      <ArrowUpRight size={14} />
                      {stat.change}
                    </span>
                  </div>

                  <p className="stat-description">
                    {stat.description}
                  </p>
                </div>
              )
            })}
          </section>

          <section className="tickets-section">
            <div className="section-header">
              <div>
                <h2>Recent Support Tickets</h2>
                <p>Monitor your latest customer requests.</p>
              </div>

              <button className="view-all-button">
                View all tickets
                <ArrowUpRight size={16} />
              </button>
            </div>

            <div className="table-wrapper">
              <table>
                <thead>
                  <tr>
                    <th>Ticket ID</th>
                    <th>Customer</th>
                    <th>Issue</th>
                    <th>Assigned Agent</th>
                    <th>Priority</th>
                    <th>Status</th>
                  </tr>
                </thead>

                <tbody>
                  {tickets.map((ticket) => (
                    <tr key={ticket.id}>
                      <td className="ticket-id">{ticket.id}</td>
                      <td>{ticket.customer}</td>
                      <td>{ticket.issue}</td>
                      <td>{ticket.agent}</td>
                      <td>
                        <span className={`priority ${ticket.priority.toLowerCase()}`}>
                          {ticket.priority}
                        </span>
                      </td>
                      <td>
                        <span className={`status ${ticket.status.toLowerCase()}`}>
                          {ticket.status}
                        </span>
                      </td>
                    </tr>
                  ))}
                </tbody>
              </table>
            </div>
          </section>

          <footer className="dashboard-footer">
            ShopEase AI Customer Support Platform
            <span>Powered by Agentic AI</span>
          </footer>
        </section>
  </main>
  )
}

export default App
