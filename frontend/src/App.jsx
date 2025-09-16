import { useState } from 'react'
import { BrowserRouter as Router, Routes, Route, Navigate } from 'react-router-dom'
import { Button } from '@/components/ui/button.jsx'
import { Card, CardContent, CardDescription, CardHeader, CardTitle } from '@/components/ui/card.jsx'
import { Input } from '@/components/ui/input.jsx'
import { Label } from '@/components/ui/label.jsx'
import { 
  Building2, 
  Users, 
  Home, 
  Receipt, 
  DollarSign, 
  FileText, 
  BarChart3,
  Settings,
  LogOut,
  Menu,
  X
} from 'lucide-react'
import { PropertiesPage } from '@/components/PropertiesPage.jsx'
import './App.css'

// مكون تسجيل الدخول
function LoginPage({ onLogin }) {
  const [username, setUsername] = useState('')
  const [password, setPassword] = useState('')
  const [loading, setLoading] = useState(false)

  const handleLogin = async (e) => {
    e.preventDefault()
    setLoading(true)
    
    try {
      const response = await fetch('/api/auth/login', {
        method: 'POST',
        headers: {
          'Content-Type': 'application/json',
        },
        body: JSON.stringify({ username, password }),
      })
      
      const data = await response.json()
      
      if (response.ok) {
        onLogin(data.user)
      } else {
        alert(data.error || 'خطأ في تسجيل الدخول')
      }
    } catch (error) {
      alert('خطأ في الاتصال بالخادم')
    } finally {
      setLoading(false)
    }
  }

  return (
    <div className="min-h-screen bg-gradient-to-br from-blue-50 to-indigo-100 flex items-center justify-center p-4">
      <Card className="w-full max-w-md">
        <CardHeader className="text-center">
          <div className="mx-auto mb-4 w-16 h-16 bg-blue-600 rounded-full flex items-center justify-center">
            <Building2 className="w-8 h-8 text-white" />
          </div>
          <CardTitle className="text-2xl font-bold">BroMan Real Estate</CardTitle>
          <CardDescription>نظام المحاسبة والإدارة</CardDescription>
        </CardHeader>
        <CardContent>
          <form onSubmit={handleLogin} className="space-y-4">
            <div className="space-y-2">
              <Label htmlFor="username">اسم المستخدم</Label>
              <Input
                id="username"
                type="text"
                value={username}
                onChange={(e) => setUsername(e.target.value)}
                required
                className="text-right"
                dir="rtl"
              />
            </div>
            <div className="space-y-2">
              <Label htmlFor="password">كلمة المرور</Label>
              <Input
                id="password"
                type="password"
                value={password}
                onChange={(e) => setPassword(e.target.value)}
                required
              />
            </div>
            <Button type="submit" className="w-full" disabled={loading}>
              {loading ? 'جاري تسجيل الدخول...' : 'تسجيل الدخول'}
            </Button>
          </form>
        </CardContent>
      </Card>
    </div>
  )
}

// مكون الشريط الجانبي
function Sidebar({ user, onLogout, currentPage, onPageChange, isOpen, onToggle }) {
  const menuItems = [
    { id: 'dashboard', label: 'لوحة التحكم', icon: BarChart3 },
    { id: 'properties', label: 'العقارات', icon: Home },
    { id: 'clients', label: 'العملاء', icon: Users },
    { id: 'transactions', label: 'المعاملات', icon: Receipt },
    { id: 'expenses', label: 'المصروفات', icon: DollarSign },
    { id: 'employees', label: 'الموظفين', icon: Users },
    { id: 'reports', label: 'التقارير', icon: FileText },
    { id: 'settings', label: 'الإعدادات', icon: Settings },
  ]

  return (
    <>
      {/* Overlay for mobile */}
      {isOpen && (
        <div 
          className="fixed inset-0 bg-black bg-opacity-50 z-40 lg:hidden"
          onClick={onToggle}
        />
      )}
      
      {/* Sidebar */}
      <div className={`fixed top-0 right-0 h-full w-64 bg-white shadow-lg transform transition-transform duration-300 ease-in-out z-50 ${
        isOpen ? 'translate-x-0' : 'translate-x-full'
      } lg:translate-x-0 lg:static lg:z-auto`}>
        <div className="p-6 border-b">
          <div className="flex items-center justify-between">
            <div className="flex items-center space-x-3 space-x-reverse">
              <div className="w-10 h-10 bg-blue-600 rounded-full flex items-center justify-center">
                <Building2 className="w-6 h-6 text-white" />
              </div>
              <div className="text-right">
                <h2 className="font-bold text-lg">BroMan</h2>
                <p className="text-sm text-gray-600">Real Estate</p>
              </div>
            </div>
            <Button
              variant="ghost"
              size="sm"
              onClick={onToggle}
              className="lg:hidden"
            >
              <X className="w-4 h-4" />
            </Button>
          </div>
        </div>
        
        <div className="p-4">
          <div className="mb-6 p-3 bg-gray-50 rounded-lg text-right">
            <p className="font-medium">{user.first_name} {user.last_name}</p>
            <p className="text-sm text-gray-600">{user.role}</p>
          </div>
          
          <nav className="space-y-2">
            {menuItems.map((item) => {
              const Icon = item.icon
              return (
                <button
                  key={item.id}
                  onClick={() => {
                    onPageChange(item.id)
                    if (window.innerWidth < 1024) onToggle()
                  }}
                  className={`w-full flex items-center space-x-3 space-x-reverse px-3 py-2 rounded-lg text-right transition-colors ${
                    currentPage === item.id
                      ? 'bg-blue-100 text-blue-700'
                      : 'text-gray-700 hover:bg-gray-100'
                  }`}
                >
                  <Icon className="w-5 h-5" />
                  <span>{item.label}</span>
                </button>
              )
            })}
          </nav>
        </div>
        
        <div className="absolute bottom-4 left-4 right-4">
          <Button
            variant="outline"
            onClick={onLogout}
            className="w-full flex items-center space-x-2 space-x-reverse"
          >
            <LogOut className="w-4 h-4" />
            <span>تسجيل الخروج</span>
          </Button>
        </div>
      </div>
    </>
  )
}

// مكون لوحة التحكم
function Dashboard() {
  return (
    <div className="space-y-6">
      <h1 className="text-3xl font-bold text-right">لوحة التحكم</h1>
      
      <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-4 gap-6">
        <Card>
          <CardHeader className="flex flex-row items-center justify-between space-y-0 pb-2">
            <CardTitle className="text-sm font-medium">إجمالي العقارات</CardTitle>
            <Home className="h-4 w-4 text-muted-foreground" />
          </CardHeader>
          <CardContent>
            <div className="text-2xl font-bold">245</div>
            <p className="text-xs text-muted-foreground">+20.1% من الشهر الماضي</p>
          </CardContent>
        </Card>
        
        <Card>
          <CardHeader className="flex flex-row items-center justify-between space-y-0 pb-2">
            <CardTitle className="text-sm font-medium">العملاء النشطين</CardTitle>
            <Users className="h-4 w-4 text-muted-foreground" />
          </CardHeader>
          <CardContent>
            <div className="text-2xl font-bold">1,234</div>
            <p className="text-xs text-muted-foreground">+15.3% من الشهر الماضي</p>
          </CardContent>
        </Card>
        
        <Card>
          <CardHeader className="flex flex-row items-center justify-between space-y-0 pb-2">
            <CardTitle className="text-sm font-medium">المعاملات هذا الشهر</CardTitle>
            <Receipt className="h-4 w-4 text-muted-foreground" />
          </CardHeader>
          <CardContent>
            <div className="text-2xl font-bold">89</div>
            <p className="text-xs text-muted-foreground">+8.2% من الشهر الماضي</p>
          </CardContent>
        </Card>
        
        <Card>
          <CardHeader className="flex flex-row items-center justify-between space-y-0 pb-2">
            <CardTitle className="text-sm font-medium">إجمالي الإيرادات</CardTitle>
            <DollarSign className="h-4 w-4 text-muted-foreground" />
          </CardHeader>
          <CardContent>
            <div className="text-2xl font-bold">$45,231.89</div>
            <p className="text-xs text-muted-foreground">+12.5% من الشهر الماضي</p>
          </CardContent>
        </Card>
      </div>
      
      <div className="grid grid-cols-1 lg:grid-cols-2 gap-6">
        <Card>
          <CardHeader>
            <CardTitle>المعاملات الأخيرة</CardTitle>
          </CardHeader>
          <CardContent>
            <div className="space-y-4">
              <div className="flex items-center justify-between">
                <div className="text-right">
                  <p className="font-medium">بيع شقة - الزمالك</p>
                  <p className="text-sm text-gray-600">أحمد محمد</p>
                </div>
                <div className="text-left">
                  <p className="font-bold text-green-600">+$25,000</p>
                  <p className="text-sm text-gray-600">اليوم</p>
                </div>
              </div>
              <div className="flex items-center justify-between">
                <div className="text-right">
                  <p className="font-medium">إيجار مكتب - المعادي</p>
                  <p className="text-sm text-gray-600">سارة أحمد</p>
                </div>
                <div className="text-left">
                  <p className="font-bold text-green-600">+$1,200</p>
                  <p className="text-sm text-gray-600">أمس</p>
                </div>
              </div>
            </div>
          </CardContent>
        </Card>
        
        <Card>
          <CardHeader>
            <CardTitle>المصروفات الأخيرة</CardTitle>
          </CardHeader>
          <CardContent>
            <div className="space-y-4">
              <div className="flex items-center justify-between">
                <div className="text-right">
                  <p className="font-medium">تسويق رقمي</p>
                  <p className="text-sm text-gray-600">إعلانات فيسبوك</p>
                </div>
                <div className="text-left">
                  <p className="font-bold text-red-600">-$500</p>
                  <p className="text-sm text-gray-600">اليوم</p>
                </div>
              </div>
              <div className="flex items-center justify-between">
                <div className="text-right">
                  <p className="font-medium">مصروفات مكتب</p>
                  <p className="text-sm text-gray-600">كهرباء وماء</p>
                </div>
                <div className="text-left">
                  <p className="font-bold text-red-600">-$300</p>
                  <p className="text-sm text-gray-600">أمس</p>
                </div>
              </div>
            </div>
          </CardContent>
        </Card>
      </div>
    </div>
  )
}

// مكون صفحة فارغة للصفحات الأخرى
function PlaceholderPage({ title }) {
  return (
    <div className="space-y-6">
      <h1 className="text-3xl font-bold text-right">{title}</h1>
      <Card>
        <CardContent className="p-6">
          <p className="text-center text-gray-600">هذه الصفحة قيد التطوير...</p>
        </CardContent>
      </Card>
    </div>
  )
}

// التطبيق الرئيسي
function App() {
  const [user, setUser] = useState(null)
  const [currentPage, setCurrentPage] = useState('dashboard')
  const [sidebarOpen, setSidebarOpen] = useState(false)

  const handleLogin = (userData) => {
    setUser(userData)
  }

  const handleLogout = () => {
    setUser(null)
    setCurrentPage('dashboard')
  }

  const renderPage = () => {
    switch (currentPage) {
      case 'dashboard':
        return <Dashboard />
      case 'properties':
        return <PropertiesPage />
      case 'clients':
        return <PlaceholderPage title="العملاء" />
      case 'transactions':
        return <PlaceholderPage title="المعاملات" />
      case 'expenses':
        return <PlaceholderPage title="المصروفات" />
      case 'employees':
        return <PlaceholderPage title="الموظفين" />
      case 'reports':
        return <PlaceholderPage title="التقارير" />
      case 'settings':
        return <PlaceholderPage title="الإعدادات" />
      default:
        return <Dashboard />
    }
  }

  if (!user) {
    return <LoginPage onLogin={handleLogin} />
  }

  return (
    <div className="min-h-screen bg-gray-50 flex" dir="rtl">
      <Sidebar
        user={user}
        onLogout={handleLogout}
        currentPage={currentPage}
        onPageChange={setCurrentPage}
        isOpen={sidebarOpen}
        onToggle={() => setSidebarOpen(!sidebarOpen)}
      />
      
      <div className="flex-1 lg:mr-64">
        <header className="bg-white shadow-sm border-b px-6 py-4">
          <div className="flex items-center justify-between">
            <Button
              variant="ghost"
              size="sm"
              onClick={() => setSidebarOpen(!sidebarOpen)}
              className="lg:hidden"
            >
              <Menu className="w-5 h-5" />
            </Button>
            <div className="text-right">
              <h1 className="text-xl font-semibold">نظام إدارة العقارات والمحاسبة</h1>
              <p className="text-sm text-gray-600">BroMan Real Estate</p>
            </div>
          </div>
        </header>
        
        <main className="p-6">
          {renderPage()}
        </main>
      </div>
    </div>
  )
}

export default App
