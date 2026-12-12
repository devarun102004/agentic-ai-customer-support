
import {
  Search,
  Users,
  ShoppingBag,
  MessageSquare,
  Eye,
} from 'lucide-react'

const customers = [
  {
    id: 'CUS-001',
    name: 'Rahul Sharma',
    email: 'rahul@example.com',
    phone: '+91 9876543210',
    orders: 12,
    tickets: 3,
    status: 'Active',
  },
  {
    id: 'CUS-002',
    name: 'Priya Verma',
    email: 'priya@example.com',
    phone: '+91 9876543211',
    orders: 8,
    tickets: 2,
    status: 'Active',
  },
  {
    id: 'CUS-003',
    name: 'Amit Kumar',
    email: 'amit@example.com',
    phone: '+91 9876543212',
    orders: 5,
    tickets: 1,
    status: 'Active',
  },
  {
    id: 'CUS-004',
    name: 'Neha Singh',
    email: 'neha@example.com',
    phone: '+91 9876543213',
    orders: 15,
    tickets: 4,
    status: 'Inactive',
  },
]

function Customers() {
  return (
    <main className="main-content">
      <header className="topbar">
        <div>
          <h1>Customers</h1>
          <p>View and manage your ShopEase customers.</p>
        </div>
      </header>

      <section className="dashboard-content">
        <div className="ticket-summary">
          <div className="ticket-summary-card">
            <Users size={22} />
            <div>
              <h3>2,450</h3>
              <p>Total Customers</p>
            </div>
          </div>

          <div className="ticket-summary-card">
            <ShoppingBag size={22} />
            <div>
              <h3>1,890</h3>
              <p>Active Customers</p>
            </div>
          </div>

          <div className="ticket-summary-card">
            <MessageSquare size={22} />
            <div>
              <h3>156</h3>
              <p>Support Requests</p>
            </div>
          </div>
        </div>

        <section className="tickets-section">
          <div className="section-header">
            <div>
              <h2>All Customers</h2>
              <p>Customer information and support activity.</p>
            </div>
          </div>

          <div className="ticket-toolbar">
            <div className="search-box">
              <Search size={18} />
              <input placeholder="Search customers..." />
            </div>
          </div>

          <div className="table-wrapper">
            <table>
              <thead>
                <tr>
                  <th>Customer ID</th>
                  <th>Customer</th>
                  <th>Phone</th>
                  <th>Total Orders</th>
                  <th>Support Tickets</th>
                  <th>Status</th>
                  <th>Action</th>
                </tr>
              </thead>

              <tbody>
                {customers.map((customer) => (
                  <tr key={customer.id}>
                    <td className="ticket-id">{customer.id}</td>
                    <td>
                      <strong>{customer.name}</strong>
                      <br />
                      <small>{customer.email}</small>
                    </td>
                    <td>{customer.phone}</td>
                    <td>{customer.orders}</td>
                    <td>{customer.tickets}</td>
                    <td>
                      <span
                        className={`status ${
                          customer.status === 'Active' ? 'resolved' : 'pending'
                        }`}
                      >
                        {customer.status}
                      </span>
                    </td>
                    <td>
                      <button
                        type="button"
                        className="ticket-view-button"
                        title="View customer"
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

export default Customers
