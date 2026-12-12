
import {
    LayoutDashboard,
    MessageSquare,
    Ticket,
    Users,
    BookOpen,
    BarChart3,
    Settings,
    Headphones,
    LogOut,
} from 'lucide-react'

import { NavLink } from 'react-router-dom'

const menuItems = [
    { label: 'Dashboard', icon: LayoutDashboard, path: '/' },
    { label: 'AI Chat', icon: MessageSquare, path: '/chat' },
    { label: 'Tickets', icon: Ticket, path: '/tickets' },
    { label: 'Customers', icon: Users, path: '/customers' },
    { label: 'Knowledge Base', icon: BookOpen, path: '/knowledge-base' },
    { label: 'Analytics', icon: BarChart3, path: '/analytics' },
]

function Sidebar() {
    return (
        <aside className="sidebar">
            <div className="sidebar-brand">
                <div className="brand-icon">
                    <Headphones size={22} />
                </div>
                <div>
                    <h2>ShopEase</h2>
                    <span>AI Support Platform</span>
                </div>
            </div>

            <div className="sidebar-section">
                <p className="sidebar-heading">MENU</p>

                <nav className="sidebar-nav">
                    {menuItems.map((item) => {
                        const Icon = item.icon

                        return (
                            <NavLink
                                to={item.path}
                                key={item.label}
                                end={item.path === '/'}
                                className={({ isActive }) =>
                                    `nav-item ${isActive ? 'active' : ''}`
                                }
                            >
                                <Icon size={19} />
                                <span>{item.label}</span>
                            </NavLink>
                        )
                    })}
                </nav>
            </div>

            <div className="sidebar-bottom">
                <NavLink
                    to="/settings"
                    onClick={() => console.log("Settings clicked")}
                    className={({ isActive }) =>
                        `nav-item ${isActive ? 'active' : ''}`
                    }
                >
                    <Settings size={19} />
                    <span>Settings</span>
                </NavLink>

                <div className="sidebar-profile">
                    <div className="profile-avatar">AJ</div>
                    <div className="profile-info">
                        <strong>Admin User</strong>
                        <span>Administrator</span>
                    </div>
                    <LogOut size={17} />
                </div>
            </div>
        </aside>
    )
}

export default Sidebar
