import React, { useState } from 'react'
import { Link, useNavigate } from 'react-router-dom'
import { useAuthStore } from '../store/authStore'
import { Menu, X, LogOut } from 'lucide-react'

interface LayoutProps {
  children: React.ReactNode
}

function Layout({ children }: LayoutProps) {
  const { user, logout } = useAuthStore()
  const navigate = useNavigate()
  const [sidebarOpen, setSidebarOpen] = useState(true)

  const handleLogout = () => {
    logout()
    navigate('/login')
  }

  const navItems = [
    { label: 'Dashboard', href: '/dashboard', icon: '📊' },
    { label: 'Research', href: '#', icon: '🔍', disabled: true },
    { label: 'Sources', href: '#', icon: '📚', disabled: true },
    { label: 'Claims', href: '#', icon: '✓', disabled: true },
    { label: 'Article Builder', href: '#', icon: '✍️', disabled: true },
    { label: 'Citations', href: '#', icon: '📖', disabled: true },
    { label: 'Media Library', href: '#', icon: '🖼️', disabled: true },
    { label: 'Compliance', href: '#', icon: '✅', disabled: true },
    { label: 'Reports', href: '#', icon: '📈', disabled: true },
    { label: 'Settings', href: '#', icon: '⚙️', disabled: true },
  ]

  return (
    <div className="flex h-screen bg-slate-100">
      {/* Sidebar */}
      <div
        className={`${
          sidebarOpen ? 'w-64' : 'w-20'
        } bg-slate-900 text-white transition-all duration-300 flex flex-col`}
      >
        {/* Logo */}
        <div className="p-4 border-b border-slate-700 flex items-center justify-between">
          {sidebarOpen && (
            <div>
              <h1 className="text-xl font-bold text-primary-400">NSWF</h1>
              <p className="text-xs text-slate-400 truncate">Wiki Platform</p>
            </div>
          )}
          <button
            onClick={() => setSidebarOpen(!sidebarOpen)}
            className="p-1 hover:bg-slate-800 rounded"
          >
            {sidebarOpen ? <X size={20} /> : <Menu size={20} />}
          </button>
        </div>

        {/* Navigation */}
        <nav className="flex-1 overflow-y-auto p-4 space-y-2">
          {navItems.map((item) => (
            <Link
              key={item.label}
              to={item.href}
              onClick={(e) => item.disabled && e.preventDefault()}
              className={`flex items-center gap-3 px-4 py-2 rounded-lg transition-colors ${
                item.disabled
                  ? 'text-slate-500 cursor-not-allowed'
                  : 'hover:bg-slate-800 text-slate-300'
              }`}
              title={item.disabled ? 'Coming in Phase 2+' : ''}
            >
              <span className="text-lg">{item.icon}</span>
              {sidebarOpen && <span className="text-sm">{item.label}</span>}
            </Link>
          ))}
        </nav>

        {/* User Info & Logout */}
        <div className="p-4 border-t border-slate-700">
          {sidebarOpen && (
            <div className="mb-4">
              <p className="text-xs text-slate-400">Logged in as</p>
              <p className="text-sm font-semibold truncate">{user?.username}</p>
              <p className="text-xs text-primary-400 capitalize">{user?.role}</p>
            </div>
          )}
          <button
            onClick={handleLogout}
            className="w-full flex items-center justify-center gap-2 px-4 py-2 bg-slate-800 hover:bg-slate-700 rounded-lg transition-colors"
          >
            <LogOut size={18} />
            {sidebarOpen && <span className="text-sm">Logout</span>}
          </button>
        </div>
      </div>

      {/* Main Content */}
      <div className="flex-1 flex flex-col overflow-hidden">
        {/* Top Bar */}
        <div className="bg-white border-b border-slate-200 px-8 py-4 flex items-center justify-between">
          <h2 className="text-2xl font-bold text-slate-900">
            Nisarg Srishti Welfare Foundation
          </h2>
          <p className="text-slate-600 text-sm">
            Phase 1: Research Platform Setup ✓
          </p>
        </div>

        {/* Page Content */}
        <div className="flex-1 overflow-auto p-8">
          {children}
        </div>
      </div>
    </div>
  )
}

export default Layout
