
import {
  MessageSquare,
  CheckCircle,
  Clock,
  TrendingUp,
  Bot,
  Users,
} from 'lucide-react'

const performance = [
  {
    name: 'Order Agent',
    conversations: 420,
    resolved: 380,
    rate: 90,
  },
  {
    name: 'Refund Agent',
    conversations: 310,
    resolved: 265,
    rate: 85,
  },
  {
    name: 'Product Agent',
    conversations: 280,
    resolved: 250,
    rate: 89,
  },
  {
    name: 'General Support Agent',
    conversations: 274,
    resolved: 220,
    rate: 80,
  },
]

function Analytics() {
  return (
    <main className="main-content">
      <header className="topbar">
        <div>
          <h1>Analytics</h1>
          <p>Monitor support performance and AI agent activity.</p>
        </div>
      </header>

      <section className="dashboard-content">
        <div className="ticket-summary">
          <div className="ticket-summary-card">
            <MessageSquare size={22} />
            <div>
              <h3>1,284</h3>
              <p>Total Conversations</p>
            </div>
          </div>

          <div className="ticket-summary-card">
            <CheckCircle size={22} />
            <div>
              <h3>856</h3>
              <p>Resolved Conversations</p>
            </div>
          </div>

          <div className="ticket-summary-card">
            <Clock size={22} />
            <div>
              <h3>4.2 min</h3>
              <p>Average Response Time</p>
            </div>
          </div>
        </div>

        <section className="tickets-section">
          <div className="section-header">
            <div>
              <h2>AI Agent Performance</h2>
              <p>Compare the performance of your support agents.</p>
            </div>
          </div>

          <div className="agent-performance-list">
            {performance.map((agent) => (
              <div className="agent-performance-card" key={agent.name}>
                <div className="agent-performance-header">
                  <div className="agent-performance-name">
                    <div className="agent-performance-icon">
                      <Bot size={20} />
                    </div>

                    <div>
                      <h3>{agent.name}</h3>
                      <p>{agent.conversations} conversations</p>
                    </div>
                  </div>

                  <strong>{agent.rate}%</strong>
                </div>

                <div className="performance-progress">
                  <div
                    className="performance-progress-fill"
                    style={{ width: `${agent.rate}%` }}
                  />
                </div>

                <p className="performance-description">
                  {agent.resolved} conversations resolved
                </p>
              </div>
            ))}
          </div>
        </section>

        <section className="tickets-section analytics-overview">
          <div className="section-header">
            <div>
              <h2>Support Overview</h2>
              <p>Additional customer support metrics.</p>
            </div>
          </div>

          <div className="analytics-extra-grid">
            <div>
              <TrendingUp size={23} />
              <h3>92%</h3>
              <p>Customer Satisfaction</p>
            </div>

            <div>
              <Users size={23} />
              <h3>24</h3>
              <p>Escalated Conversations</p>
            </div>
          </div>
        </section>
      </section>
    </main>
  )
}

export default Analytics
