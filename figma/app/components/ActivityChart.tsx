import { AreaChart, Area, XAxis, YAxis, CartesianGrid, Tooltip, ResponsiveContainer } from 'recharts';

interface ActivityChartProps {
  data?: Array<{
    name: string;
    reservations: number;
    itineraires: number;
  }>;
}

const defaultData = [
  { name: 'Jan', reservations: 4000, itineraires: 2400 },
  { name: 'Fév', reservations: 3000, itineraires: 1398 },
  { name: 'Mar', reservations: 2000, itineraires: 9800 },
  { name: 'Avr', reservations: 2780, itineraires: 3908 },
  { name: 'Mai', reservations: 1890, itineraires: 4800 },
  { name: 'Juin', reservations: 2390, itineraires: 3800 },
  { name: 'Juil', reservations: 3490, itineraires: 4300 },
  { name: 'Août', reservations: 4200, itineraires: 5100 },
  { name: 'Sep', reservations: 3800, itineraires: 4600 },
  { name: 'Oct', reservations: 4100, itineraires: 5200 },
  { name: 'Nov', reservations: 4500, itineraires: 5800 },
  { name: 'Déc', reservations: 5200, itineraires: 6400 },
];

export function ActivityChart({ data = defaultData }: ActivityChartProps) {
  return (
    <div className="bg-white rounded-xl p-6 shadow-sm border border-gray-100">
      <div className="mb-6">
        <h3 className="text-lg font-semibold text-gray-900 mb-1">Activité mensuelle</h3>
        <p className="text-sm text-gray-500">Réservations et itinéraires créés</p>
      </div>

      <div className="h-80">
        <ResponsiveContainer width="100%" height="100%">
          <AreaChart data={data}>
            <defs>
              <linearGradient id="colorReservations" x1="0" y1="0" x2="0" y2="1">
                <stop offset="5%" stopColor="#6366f1" stopOpacity={0.3}/>
                <stop offset="95%" stopColor="#6366f1" stopOpacity={0}/>
              </linearGradient>
              <linearGradient id="colorItineraires" x1="0" y1="0" x2="0" y2="1">
                <stop offset="5%" stopColor="#8b5cf6" stopOpacity={0.3}/>
                <stop offset="95%" stopColor="#8b5cf6" stopOpacity={0}/>
              </linearGradient>
            </defs>
            <CartesianGrid strokeDasharray="3 3" stroke="#f0f0f0" />
            <XAxis 
              dataKey="name" 
              stroke="#9ca3af"
              style={{ fontSize: '12px' }}
            />
            <YAxis 
              stroke="#9ca3af"
              style={{ fontSize: '12px' }}
            />
            <Tooltip
              contentStyle={{
                backgroundColor: 'white',
                border: '1px solid #e5e7eb',
                borderRadius: '8px',
                boxShadow: '0 4px 6px -1px rgb(0 0 0 / 0.1)'
              }}
            />
            <Area 
              type="monotone" 
              dataKey="reservations" 
              stroke="#6366f1" 
              strokeWidth={2}
              fillOpacity={1} 
              fill="url(#colorReservations)"
              name="Réservations"
            />
            <Area 
              type="monotone" 
              dataKey="itineraires" 
              stroke="#8b5cf6" 
              strokeWidth={2}
              fillOpacity={1} 
              fill="url(#colorItineraires)"
              name="Itinéraires"
            />
          </AreaChart>
        </ResponsiveContainer>
      </div>

      {/* Legend */}
      <div className="flex items-center justify-center gap-6 mt-4">
        <div className="flex items-center gap-2">
          <div className="w-3 h-3 rounded-full bg-indigo-500"></div>
          <span className="text-sm text-gray-600">Réservations</span>
        </div>
        <div className="flex items-center gap-2">
          <div className="w-3 h-3 rounded-full bg-purple-500"></div>
          <span className="text-sm text-gray-600">Itinéraires</span>
        </div>
      </div>
    </div>
  );
}
