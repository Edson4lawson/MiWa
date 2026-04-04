import { useState } from 'react';
import { Users, Calendar, MapPin, DollarSign } from 'lucide-react';
import { Sidebar } from './components/Sidebar';
import { Topbar } from './components/Topbar';
import { StatCard } from './components/StatCard';
import { ActivityChart } from './components/ActivityChart';
import { PartnersTable } from './components/PartnersTable';
import { RecentActivity } from './components/RecentActivity';

export default function App() {
  const [isMobileSidebarOpen, setIsMobileSidebarOpen] = useState(false);
  const [activeMenuItem, setActiveMenuItem] = useState('dashboard');

  const statsData = [
    {
      title: 'Utilisateurs',
      value: '2,453',
      icon: Users,
      trend: { value: 12.5, isPositive: true },
      color: 'blue' as const
    },
    {
      title: 'Réservations',
      value: '1,238',
      icon: Calendar,
      trend: { value: 8.2, isPositive: true },
      color: 'green' as const
    },
    {
      title: 'Itinéraires AI',
      value: '845',
      icon: MapPin,
      trend: { value: 24.7, isPositive: true },
      color: 'purple' as const
    },
    {
      title: 'Revenus',
      value: '52,840€',
      icon: DollarSign,
      trend: { value: 3.1, isPositive: false },
      color: 'orange' as const
    }
  ];

  return (
    <div className="min-h-screen bg-gray-50">
      {/* Sidebar */}
      <Sidebar 
        activeItem={activeMenuItem}
        onItemClick={setActiveMenuItem}
        isMobileOpen={isMobileSidebarOpen}
      />

      {/* Mobile Overlay */}
      {isMobileSidebarOpen && (
        <div 
          className="fixed inset-0 bg-black/50 z-30 lg:hidden"
          onClick={() => setIsMobileSidebarOpen(false)}
        />
      )}

      {/* Main Content */}
      <div className="lg:ml-64">
        {/* Topbar */}
        <Topbar 
          userName="Edson Lawson"
          onMenuClick={() => setIsMobileSidebarOpen(!isMobileSidebarOpen)}
        />

        {/* Dashboard Content */}
        <main className="pt-16 p-6 md:p-8">
          {/* Stats Grid */}
          <div className="grid grid-cols-1 md:grid-cols-2 xl:grid-cols-4 gap-6 mb-8">
            {statsData.map((stat, index) => (
              <StatCard
                key={index}
                title={stat.title}
                value={stat.value}
                icon={stat.icon}
                trend={stat.trend}
                color={stat.color}
              />
            ))}
          </div>

          {/* Activity Chart */}
          <div className="mb-8">
            <ActivityChart />
          </div>

          {/* Bottom Grid - Partners Table & Recent Activity */}
          <div className="grid grid-cols-1 xl:grid-cols-3 gap-8">
            {/* Partners Table - Takes 2 columns on large screens */}
            <div className="xl:col-span-2">
              <PartnersTable />
            </div>

            {/* Recent Activity - Takes 1 column on large screens */}
            <div className="xl:col-span-1">
              <RecentActivity />
            </div>
          </div>
        </main>
      </div>
    </div>
  );
}
