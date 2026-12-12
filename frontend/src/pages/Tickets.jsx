
import {
  Search,
  Filter,
  Eye,
  Clock,
  CheckCircle,
  AlertCircle,
} from 'lucide-react'

const tickets = [
  {
    id: 'TK-1024',
    customer: 'Rahul Sharma',
    email: 'rahul@example.com',
    issue: 'Order delivery delayed',
    agent: 'Order Agent',
    priority: 'High',
    status: 'Pending',
    date: '13 Dec 2026',
  },
  {
    id: 'TK-1023',
    customer: 'Priya Verma',
    email: 'priya@example.com',
    issue: 'Refund request',
    agent: 'Refund Agent',
    priority: 'Medium',
    status: 'Resolved',
    date: '12 Dec 2026',
  },
  {
    id: 'TK-1022',
    customer: 'Amit Kumar',
    email: 'amit@example.com',
    issue: 'Product information',
    agent: 'Product Agent',
    priority: 'Low',
    status: 'Resolved',
    date: '12 Dec 2026',
  },
  {
    id: 'TK-1021',
    customer: 'Neha Singh',
    email: 'neha@example.com',
    issue: 'Damaged product complaint',
    agent: 'Human Support',
    priority: 'High',
    status: 'Escalated',
    date: '11 Dec 2026',
  },
]

function Tickets() {
  return (
    <main className="main-content">
      <header className="topbar">
        <div>
          <h1>Support Tickets</h1>
          <p>Manage and track customer support requests.</p>
        </div>
      </header>

      <section className="dashboard-content">
        <div className="ticket-summary">
          <div className="ticket-summary-card">
            <Clock size={22} />
            <div>
              <h3>128</h3>
              <p>Pending Tickets</p>
            </div>
          </div>

          <div className="ticket-summary-card">
            <CheckCircle size={22} />
            <div>
              <h3>856</h3>
              <p>Resolved Tickets</p>
            </div>
          </div>

          <div className="ticket-summary-card">
            <AlertCircle size={22} />
            <div>
              <h3>24</h3>
              <p>Escalated Tickets</p>
            </div>
          </div>
        </div>

        <section className="tickets-section">
          <div className="section-header">
            <div>
              <h2>All Support Tickets</h2>
              <p>View and manage customer requests.</p>
            </div>
          </div>

          <div className="ticket-toolbar">
            <div className="search-box">
              <Search size={18} />
              <input placeholder="Search tickets..." />
            </div>

            <button className="ticket-filter-button">
              <Filter size={17} />
              Filters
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
                  <th>Date</th>
                  <th>Action</th>
                </tr>
              </thead>

              <tbody>
                {tickets.map((ticket) => (
                  <tr key={ticket.id}>
                    <td className="ticket-id">#{ticket.id}</td>
                    <td>
                      <strong>{ticket.customer}</strong>
                      <br />
                      <small>{ticket.email}</small>
                    </td>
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
                    <td>{ticket.date}</td>
                    <td>
                      <button
                        className="ticket-view-button"
                        title="View ticket"
                        type="button"
                      >
                        <Eye size={17} />
                      </button>
                    </td>
                  </tr>
                ))}
              </tbody>
            </table>
          </div>
        </section>
      </section>
    </main>
  )
}

export default Tickets
