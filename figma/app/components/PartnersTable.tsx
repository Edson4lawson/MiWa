import { MoreVertical, TrendingUp, TrendingDown } from 'lucide-react';
import { Avatar, AvatarFallback } from './ui/avatar';

interface Partner {
  id: string;
  name: string;
  email: string;
  bookings: number;
  revenue: string;
  trend: number;
  status: 'active' | 'inactive';
}

interface PartnersTableProps {
  partners?: Partner[];
}

const defaultPartners: Partner[] = [
  { 
    id: '1', 
    name: 'Hôtel Renaissance', 
    email: 'contact@renaissance.com', 
    bookings: 245, 
    revenue: '12,450€',
    trend: 12.5,
    status: 'active'
  },
  { 
    id: '2', 
    name: 'Villa Tropicale', 
    email: 'info@villatropicale.com', 
    bookings: 198, 
    revenue: '9,800€',
    trend: -3.2,
    status: 'active'
  },
  { 
    id: '3', 
    name: 'Resort Paradise', 
    email: 'hello@paradise.com', 
    bookings: 321, 
    revenue: '18,750€',
    trend: 22.8,
    status: 'active'
  },
  { 
    id: '4', 
    name: 'Auberge du Soleil', 
    email: 'contact@auberge.fr', 
    bookings: 156, 
    revenue: '7,200€',
    trend: 8.1,
    status: 'active'
  },
  { 
    id: '5', 
    name: 'Château Élégance', 
    email: 'info@chateau.fr', 
    bookings: 89, 
    revenue: '5,340€',
    trend: -5.4,
    status: 'inactive'
  },
];

export function PartnersTable({ partners = defaultPartners }: PartnersTableProps) {
  const getInitials = (name: string) => {
    return name
      .split(' ')
      .map(word => word[0])
      .join('')
      .toUpperCase()
      .slice(0, 2);
  };

  return (
    <div className="bg-white rounded-xl shadow-sm border border-gray-100 overflow-hidden">
      <div className="p-6 border-b border-gray-100">
        <h3 className="text-lg font-semibold text-gray-900 mb-1">Partenaires</h3>
        <p className="text-sm text-gray-500">Performances des partenaires actifs</p>
      </div>

      <div className="overflow-x-auto">
        <table className="w-full">
          <thead className="bg-gray-50">
            <tr>
              <th className="px-6 py-3 text-left text-xs font-medium text-gray-500 uppercase tracking-wider">
                Partenaire
              </th>
              <th className="px-6 py-3 text-left text-xs font-medium text-gray-500 uppercase tracking-wider">
                Réservations
              </th>
              <th className="px-6 py-3 text-left text-xs font-medium text-gray-500 uppercase tracking-wider">
                Revenu
              </th>
              <th className="px-6 py-3 text-left text-xs font-medium text-gray-500 uppercase tracking-wider">
                Tendance
              </th>
              <th className="px-6 py-3 text-left text-xs font-medium text-gray-500 uppercase tracking-wider">
                Statut
              </th>
              <th className="px-6 py-3 text-right text-xs font-medium text-gray-500 uppercase tracking-wider">
                Actions
              </th>
            </tr>
          </thead>
          <tbody className="divide-y divide-gray-100">
            {partners.map((partner) => (
              <tr key={partner.id} className="hover:bg-gray-50 transition-colors">
                <td className="px-6 py-4 whitespace-nowrap">
                  <div className="flex items-center gap-3">
                    <Avatar className="w-10 h-10 bg-gradient-to-br from-indigo-400 to-purple-500">
                      <AvatarFallback className="bg-gradient-to-br from-indigo-400 to-purple-500 text-white text-xs font-semibold">
                        {getInitials(partner.name)}
                      </AvatarFallback>
                    </Avatar>
                    <div>
                      <p className="text-sm font-medium text-gray-900">{partner.name}</p>
                      <p className="text-xs text-gray-500">{partner.email}</p>
                    </div>
                  </div>
                </td>
                <td className="px-6 py-4 whitespace-nowrap">
                  <span className="text-sm font-medium text-gray-900">{partner.bookings}</span>
                </td>
                <td className="px-6 py-4 whitespace-nowrap">
                  <span className="text-sm font-semibold text-gray-900">{partner.revenue}</span>
                </td>
                <td className="px-6 py-4 whitespace-nowrap">
                  <div className="flex items-center gap-1">
                    {partner.trend > 0 ? (
                      <>
                        <TrendingUp className="w-4 h-4 text-green-500" />
                        <span className="text-sm font-medium text-green-600">+{partner.trend}%</span>
                      </>
                    ) : (
                      <>
                        <TrendingDown className="w-4 h-4 text-red-500" />
                        <span className="text-sm font-medium text-red-600">{partner.trend}%</span>
                      </>
                    )}
                  </div>
                </td>
                <td className="px-6 py-4 whitespace-nowrap">
                  <span className={`
                    inline-flex items-center px-3 py-1 rounded-full text-xs font-medium
                    ${partner.status === 'active' 
                      ? 'bg-green-100 text-green-700' 
                      : 'bg-gray-100 text-gray-600'
                    }
                  `}>
                    {partner.status === 'active' ? 'Actif' : 'Inactif'}
                  </span>
                </td>
                <td className="px-6 py-4 whitespace-nowrap text-right">
                  <button className="p-2 hover:bg-gray-100 rounded-lg transition-colors">
                    <MoreVertical className="w-4 h-4 text-gray-500" />
                  </button>
                </td>
              </tr>
            ))}
          </tbody>
        </table>
      </div>
    </div>
  );
}
