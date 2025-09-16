import { useState, useEffect } from 'react'
import { Button } from '@/components/ui/button.jsx'
import { Card, CardContent, CardDescription, CardHeader, CardTitle } from '@/components/ui/card.jsx'
import { Input } from '@/components/ui/input.jsx'
import { Label } from '@/components/ui/label.jsx'
import { Select, SelectContent, SelectItem, SelectTrigger, SelectValue } from '@/components/ui/select.jsx'
import { Dialog, DialogContent, DialogDescription, DialogHeader, DialogTitle, DialogTrigger } from '@/components/ui/dialog.jsx'
import { Badge } from '@/components/ui/badge.jsx'
import { 
  Plus, 
  Search, 
  Edit, 
  Trash2, 
  Home,
  MapPin,
  DollarSign,
  User
} from 'lucide-react'

export function PropertiesPage() {
  const [properties, setProperties] = useState([])
  const [employees, setEmployees] = useState([])
  const [loading, setLoading] = useState(true)
  const [searchTerm, setSearchTerm] = useState('')
  const [statusFilter, setStatusFilter] = useState('all')
  const [typeFilter, setTypeFilter] = useState('all')
  const [isAddDialogOpen, setIsAddDialogOpen] = useState(false)
  const [newProperty, setNewProperty] = useState({
    property_code: '',
    title: '',
    description: '',
    property_type: '',
    address: '',
    area: '',
    price: '',
    status: 'available',
    owner_name: '',
    owner_phone: '',
    owner_email: '',
    assigned_agent_id: ''
  })

  useEffect(() => {
    fetchProperties()
    fetchEmployees()
  }, [])

  const fetchProperties = async () => {
    try {
      const response = await fetch('/api/properties')
      const data = await response.json()
      setProperties(data)
    } catch (error) {
      console.error('Error fetching properties:', error)
    } finally {
      setLoading(false)
    }
  }

  const fetchEmployees = async () => {
    try {
      const response = await fetch('/api/employees/active')
      const data = await response.json()
      setEmployees(data)
    } catch (error) {
      console.error('Error fetching employees:', error)
    }
  }

  const handleAddProperty = async (e) => {
    e.preventDefault()
    try {
      const response = await fetch('/api/properties', {
        method: 'POST',
        headers: {
          'Content-Type': 'application/json',
        },
        body: JSON.stringify(newProperty),
      })
      
      if (response.ok) {
        const data = await response.json()
        setProperties([...properties, data])
        setIsAddDialogOpen(false)
        setNewProperty({
          property_code: '',
          title: '',
          description: '',
          property_type: '',
          address: '',
          area: '',
          price: '',
          status: 'available',
          owner_name: '',
          owner_phone: '',
          owner_email: '',
          assigned_agent_id: ''
        })
      } else {
        const error = await response.json()
        alert(error.error || 'خطأ في إضافة العقار')
      }
    } catch (error) {
      alert('خطأ في الاتصال بالخادم')
    }
  }

  const getStatusBadge = (status) => {
    const statusMap = {
      available: { label: 'متاح', variant: 'default' },
      sold: { label: 'مباع', variant: 'destructive' },
      rented: { label: 'مؤجر', variant: 'secondary' },
      reserved: { label: 'محجوز', variant: 'outline' }
    }
    const statusInfo = statusMap[status] || { label: status, variant: 'default' }
    return <Badge variant={statusInfo.variant}>{statusInfo.label}</Badge>
  }

  const filteredProperties = properties.filter(property => {
    const matchesSearch = property.title.toLowerCase().includes(searchTerm.toLowerCase()) ||
                         property.property_code.toLowerCase().includes(searchTerm.toLowerCase()) ||
                         property.address.toLowerCase().includes(searchTerm.toLowerCase())
    const matchesStatus = statusFilter === 'all' || property.status === statusFilter
    const matchesType = typeFilter === 'all' || property.property_type === typeFilter
    return matchesSearch && matchesStatus && matchesType
  })

  if (loading) {
    return (
      <div className="space-y-6">
        <h1 className="text-3xl font-bold text-right">العقارات</h1>
        <div className="text-center">جاري التحميل...</div>
      </div>
    )
  }

  return (
    <div className="space-y-6">
      <div className="flex items-center justify-between">
        <h1 className="text-3xl font-bold">العقارات</h1>
        <Dialog open={isAddDialogOpen} onOpenChange={setIsAddDialogOpen}>
          <DialogTrigger asChild>
            <Button className="flex items-center space-x-2 space-x-reverse">
              <Plus className="w-4 h-4" />
              <span>إضافة عقار جديد</span>
            </Button>
          </DialogTrigger>
          <DialogContent className="max-w-2xl max-h-[90vh] overflow-y-auto">
            <DialogHeader>
              <DialogTitle>إضافة عقار جديد</DialogTitle>
              <DialogDescription>
                أدخل تفاصيل العقار الجديد
              </DialogDescription>
            </DialogHeader>
            <form onSubmit={handleAddProperty} className="space-y-4">
              <div className="grid grid-cols-2 gap-4">
                <div className="space-y-2">
                  <Label htmlFor="property_code">كود العقار</Label>
                  <Input
                    id="property_code"
                    value={newProperty.property_code}
                    onChange={(e) => setNewProperty({...newProperty, property_code: e.target.value})}
                    required
                    className="text-right"
                    dir="rtl"
                  />
                </div>
                <div className="space-y-2">
                  <Label htmlFor="title">عنوان العقار</Label>
                  <Input
                    id="title"
                    value={newProperty.title}
                    onChange={(e) => setNewProperty({...newProperty, title: e.target.value})}
                    required
                    className="text-right"
                    dir="rtl"
                  />
                </div>
              </div>
              
              <div className="grid grid-cols-2 gap-4">
                <div className="space-y-2">
                  <Label htmlFor="property_type">نوع العقار</Label>
                  <Select onValueChange={(value) => setNewProperty({...newProperty, property_type: value})}>
                    <SelectTrigger>
                      <SelectValue placeholder="اختر نوع العقار" />
                    </SelectTrigger>
                    <SelectContent>
                      <SelectItem value="apartment">شقة</SelectItem>
                      <SelectItem value="villa">فيلا</SelectItem>
                      <SelectItem value="office">مكتب</SelectItem>
                      <SelectItem value="land">أرض</SelectItem>
                      <SelectItem value="commercial">تجاري</SelectItem>
                    </SelectContent>
                  </Select>
                </div>
                <div className="space-y-2">
                  <Label htmlFor="status">الحالة</Label>
                  <Select onValueChange={(value) => setNewProperty({...newProperty, status: value})} defaultValue="available">
                    <SelectTrigger>
                      <SelectValue />
                    </SelectTrigger>
                    <SelectContent>
                      <SelectItem value="available">متاح</SelectItem>
                      <SelectItem value="sold">مباع</SelectItem>
                      <SelectItem value="rented">مؤجر</SelectItem>
                      <SelectItem value="reserved">محجوز</SelectItem>
                    </SelectContent>
                  </Select>
                </div>
              </div>

              <div className="space-y-2">
                <Label htmlFor="address">العنوان</Label>
                <Input
                  id="address"
                  value={newProperty.address}
                  onChange={(e) => setNewProperty({...newProperty, address: e.target.value})}
                  required
                  className="text-right"
                  dir="rtl"
                />
              </div>

              <div className="grid grid-cols-2 gap-4">
                <div className="space-y-2">
                  <Label htmlFor="area">المساحة (متر مربع)</Label>
                  <Input
                    id="area"
                    type="number"
                    value={newProperty.area}
                    onChange={(e) => setNewProperty({...newProperty, area: e.target.value})}
                  />
                </div>
                <div className="space-y-2">
                  <Label htmlFor="price">السعر</Label>
                  <Input
                    id="price"
                    type="number"
                    value={newProperty.price}
                    onChange={(e) => setNewProperty({...newProperty, price: e.target.value})}
                    required
                  />
                </div>
              </div>

              <div className="space-y-2">
                <Label htmlFor="description">الوصف</Label>
                <textarea
                  id="description"
                  value={newProperty.description}
                  onChange={(e) => setNewProperty({...newProperty, description: e.target.value})}
                  className="w-full p-2 border rounded-md text-right"
                  dir="rtl"
                  rows="3"
                />
              </div>

              <div className="grid grid-cols-2 gap-4">
                <div className="space-y-2">
                  <Label htmlFor="owner_name">اسم المالك</Label>
                  <Input
                    id="owner_name"
                    value={newProperty.owner_name}
                    onChange={(e) => setNewProperty({...newProperty, owner_name: e.target.value})}
                    className="text-right"
                    dir="rtl"
                  />
                </div>
                <div className="space-y-2">
                  <Label htmlFor="owner_phone">هاتف المالك</Label>
                  <Input
                    id="owner_phone"
                    value={newProperty.owner_phone}
                    onChange={(e) => setNewProperty({...newProperty, owner_phone: e.target.value})}
                  />
                </div>
              </div>

              <div className="grid grid-cols-2 gap-4">
                <div className="space-y-2">
                  <Label htmlFor="owner_email">بريد المالك الإلكتروني</Label>
                  <Input
                    id="owner_email"
                    type="email"
                    value={newProperty.owner_email}
                    onChange={(e) => setNewProperty({...newProperty, owner_email: e.target.value})}
                  />
                </div>
                <div className="space-y-2">
                  <Label htmlFor="assigned_agent_id">الوكيل المسؤول</Label>
                  <Select onValueChange={(value) => setNewProperty({...newProperty, assigned_agent_id: value})}>
                    <SelectTrigger>
                      <SelectValue placeholder="اختر الوكيل" />
                    </SelectTrigger>
                    <SelectContent>
                      {employees.map((employee) => (
                        <SelectItem key={employee.id} value={employee.id.toString()}>
                          {employee.user?.first_name} {employee.user?.last_name}
                        </SelectItem>
                      ))}
                    </SelectContent>
                  </Select>
                </div>
              </div>

              <div className="flex justify-end space-x-2 space-x-reverse">
                <Button type="button" variant="outline" onClick={() => setIsAddDialogOpen(false)}>
                  إلغاء
                </Button>
                <Button type="submit">
                  إضافة العقار
                </Button>
              </div>
            </form>
          </DialogContent>
        </Dialog>
      </div>

      {/* Filters */}
      <Card>
        <CardContent className="p-4">
          <div className="flex flex-wrap gap-4 items-center">
            <div className="flex-1 min-w-64">
              <div className="relative">
                <Search className="absolute right-3 top-1/2 transform -translate-y-1/2 text-gray-400 w-4 h-4" />
                <Input
                  placeholder="البحث في العقارات..."
                  value={searchTerm}
                  onChange={(e) => setSearchTerm(e.target.value)}
                  className="pr-10 text-right"
                  dir="rtl"
                />
              </div>
            </div>
            <Select value={statusFilter} onValueChange={setStatusFilter}>
              <SelectTrigger className="w-40">
                <SelectValue />
              </SelectTrigger>
              <SelectContent>
                <SelectItem value="all">جميع الحالات</SelectItem>
                <SelectItem value="available">متاح</SelectItem>
                <SelectItem value="sold">مباع</SelectItem>
                <SelectItem value="rented">مؤجر</SelectItem>
                <SelectItem value="reserved">محجوز</SelectItem>
              </SelectContent>
            </Select>
            <Select value={typeFilter} onValueChange={setTypeFilter}>
              <SelectTrigger className="w-40">
                <SelectValue />
              </SelectTrigger>
              <SelectContent>
                <SelectItem value="all">جميع الأنواع</SelectItem>
                <SelectItem value="apartment">شقة</SelectItem>
                <SelectItem value="villa">فيلا</SelectItem>
                <SelectItem value="office">مكتب</SelectItem>
                <SelectItem value="land">أرض</SelectItem>
                <SelectItem value="commercial">تجاري</SelectItem>
              </SelectContent>
            </Select>
          </div>
        </CardContent>
      </Card>

      {/* Properties Grid */}
      <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-6">
        {filteredProperties.map((property) => (
          <Card key={property.id} className="hover:shadow-lg transition-shadow">
            <CardHeader>
              <div className="flex items-center justify-between">
                <CardTitle className="text-lg">{property.title}</CardTitle>
                {getStatusBadge(property.status)}
              </div>
              <CardDescription className="text-right">
                كود العقار: {property.property_code}
              </CardDescription>
            </CardHeader>
            <CardContent className="space-y-4">
              <div className="flex items-center space-x-2 space-x-reverse text-sm text-gray-600">
                <Home className="w-4 h-4" />
                <span>{property.property_type}</span>
              </div>
              
              <div className="flex items-center space-x-2 space-x-reverse text-sm text-gray-600">
                <MapPin className="w-4 h-4" />
                <span className="text-right">{property.address}</span>
              </div>
              
              <div className="flex items-center space-x-2 space-x-reverse text-sm text-gray-600">
                <DollarSign className="w-4 h-4" />
                <span>${property.price?.toLocaleString()}</span>
              </div>
              
              {property.area && (
                <div className="text-sm text-gray-600 text-right">
                  المساحة: {property.area} متر مربع
                </div>
              )}
              
              {property.assigned_agent && (
                <div className="flex items-center space-x-2 space-x-reverse text-sm text-gray-600">
                  <User className="w-4 h-4" />
                  <span>
                    {property.assigned_agent.user?.first_name} {property.assigned_agent.user?.last_name}
                  </span>
                </div>
              )}
              
              <div className="flex justify-end space-x-2 space-x-reverse pt-4">
                <Button variant="outline" size="sm">
                  <Edit className="w-4 h-4" />
                </Button>
                <Button variant="outline" size="sm">
                  <Trash2 className="w-4 h-4" />
                </Button>
              </div>
            </CardContent>
          </Card>
        ))}
      </div>

      {filteredProperties.length === 0 && (
        <Card>
          <CardContent className="p-8 text-center">
            <Home className="w-12 h-12 text-gray-400 mx-auto mb-4" />
            <p className="text-gray-600">لا توجد عقارات مطابقة للبحث</p>
          </CardContent>
        </Card>
      )}
    </div>
  )
}

