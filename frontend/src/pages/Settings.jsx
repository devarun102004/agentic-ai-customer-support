
import {
  User,
  Bell,
  Shield,
  Bot,
  Globe,
  Mail,
} from 'lucide-react'

function Settings() {
  return (
    <main className="main-content">
      <header className="topbar">
        <div>
          <h1>Settings</h1>
          <p>Manage your account and platform preferences.</p>
        </div>
      </header>

      <section className="dashboard-content">
        <section className="tickets-section settings-section">
          <div className="section-header">
            <div>
              <h2>Account Settings</h2>
              <p>Manage your administrator profile.</p>
            </div>
          </div>

          <div className="settings-card">
            <div className="settings-icon">
              <User size={21} />
            </div>
            <div>
              <h3>Admin User</h3>
              <p>Administrator</p>
              <span>Profile information</span>
            </div>
          </div>
        </section>

        <section className="tickets-section settings-section">
          <div className="section-header">
            <div>
              <h2>Platform Preferences</h2>
              <p>ShopEase support platform configuration.</p>
            </div>
          </div>

          <div className="settings-list">
            <div className="settings-item">
              <div className="settings-item-icon">
                <Bell size={20} />
              </div>
              <div>
                <h3>Notifications</h3>
                <p>Manage support alerts and notifications.</p>
              </div>
            </div>

            <div className="settings-item">
              <div className="settings-item-icon">
                <Bot size={20} />
              </div>
              <div>
                <h3>AI Agent Configuration</h3>
                <p>Configure AI support agent preferences.</p>
              </div>
            </div>

            <div className="settings-item">
              <div className="settings-item-icon">
                <Shield size={20} />
              </div>
              <div>
                <h3>Security</h3>
                <p>Manage account security and access.</p>
              </div>
            </div>

            <div className="settings-item">
              <div className="settings-item-icon">
                <Globe size={20} />
              </div>
              <div>
                <h3>Language and Region</h3>
                <p>Configure platform language and region.</p>
              </div>
            </div>

            <div className="settings-item">
              <div className="settings-item-icon">
                <Mail size={20} />
              </div>
              <div>
                <h3>Email Preferences</h3>
                <p>Manage email communication preferences.</p>
              </div>
            </div>
          </div>
        </section>
      </section>
    </main>
  )
}

export default Settings
