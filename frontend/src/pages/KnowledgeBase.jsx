
import {
  Search,
  BookOpen,
  FileText,
  FileQuestion,
  Plus,
  Eye,
  Download,
} from 'lucide-react'

const documents = [
  {
    id: 1,
    title: 'Return and Refund Policy',
    category: 'Policies',
    type: 'PDF',
    updated: '10 Dec 2026',
    status: 'Published',
  },
  {
    id: 2,
    title: 'Shipping and Delivery Guidelines',
    category: 'Policies',
    type: 'PDF',
    updated: '08 Dec 2026',
    status: 'Published',
  },
  {
    id: 3,
    title: 'Frequently Asked Questions',
    category: 'FAQs',
    type: 'Document',
    updated: '05 Dec 2026',
    status: 'Published',
  },
  {
    id: 4,
    title: 'Payment and Cancellation Guide',
    category: 'Guides',
    type: 'PDF',
    updated: '02 Dec 2026',
    status: 'Draft',
  },
]

function KnowledgeBase() {
  return (
    <main className="main-content">
      <header className="topbar">
        <div>
          <h1>Knowledge Base</h1>
          <p>Manage documents and information used by AI support agents.</p>
        </div>

        <button type="button" className="ticket-filter-button">
          <Plus size={17} />
          Add Document
        </button>
      </header>

      <section className="dashboard-content">
        <div className="ticket-summary">
          <div className="ticket-summary-card">
            <BookOpen size={22} />
            <div>
              <h3>24</h3>
              <p>Total Documents</p>
            </div>
          </div>

          <div className="ticket-summary-card">
            <FileText size={22} />
            <div>
              <h3>18</h3>
              <p>Published Documents</p>
            </div>
          </div>

          <div className="ticket-summary-card">
            <FileQuestion size={22} />
            <div>
              <h3>6</h3>
              <p>FAQ Articles</p>
            </div>
          </div>
        </div>

        <section className="tickets-section">
          <div className="section-header">
            <div>
              <h2>Knowledge Documents</h2>
              <p>Information available to your AI support agents.</p>
            </div>
          </div>

          <div className="ticket-toolbar">
            <div className="search-box">
              <Search size={18} />
              <input placeholder="Search documents..." />
            </div>
          </div>

          <div className="table-wrapper">
            <table>
              <thead>
                <tr>
                  <th>Document</th>
                  <th>Category</th>
                  <th>Type</th>
                  <th>Last Updated</th>
                  <th>Status</th>
                  <th>Actions</th>
                </tr>
              </thead>

              <tbody>
                {documents.map((document) => (
                  <tr key={document.id}>
                    <td>
                      <strong>{document.title}</strong>
                    </td>
                    <td>{document.category}</td>
                    <td>{document.type}</td>
                    <td>{document.updated}</td>
                    <td>
                      <span
                        className={`status ${
                          document.status === 'Published'
                            ? 'resolved'
                            : 'pending'
                        }`}
                      >
                        {document.status}
                      </span>
                    </td>
                    <td>
                      <div className="knowledge-actions">
                        <button
                          type="button"
                          className="ticket-view-button"
                          title="View document"
                        >
                          <Eye size={17} />
                        </button>

                        <button
                          type="button"
                          className="ticket-view-button"
                          title="Download document"
                        >
                          <Download size={17} />
                        </button>
                      </div>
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

export default KnowledgeBase
