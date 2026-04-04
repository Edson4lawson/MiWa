import { Calendar, MapPin, User, DollarSign } from 'lucide-react';

interface Activity {
  id: string;
  type: 'booking' | 'itinerary' | 'user' | 'payment';
  title: string;
  description: string;
  time: string;
}

interface RecentActivityProps {
  activities?: Activity[];
}

const defaultActivities: Activity[] = [
  {
    id: '1',
    type: 'booking',
    title: 'Nouvelle réservation',
    description: 'Hôtel Renaissance - Suite Premium',
    time: 'Il y a 5 min'
  },
  {
    id: '2',
    type: 'itinerary',
    title: 'Itinéraire AI créé',
    description: 'Paris - 7 jours - Culture & Gastronomie',
    time: 'Il y a 12 min'
  },
  {
    id: '3',
    type: 'user',
    title: 'Nouvel utilisateur',
    description: 'Marie Dubois s\'est inscrite',
    time: 'Il y a 28 min'
  },
  {
    id: '4',
    type: 'payment',
    title: 'Paiement reçu',
    description: '1,250€ - Villa Tropicale',
    time: 'Il y a 1h'
  },
  {
    id: '5',
    type: 'booking',
    title: 'Réservation confirmée',
    description: 'Resort Paradise - 3 chambres',
    time: 'Il y a 2h'
  },
  {
    id: '6',
    type: 'itinerary',
    title: 'Itinéraire partagé',
    description: 'Lyon - Weekend gourmand',
    time: 'Il y a 3h'
  }
];

const iconConfig = {
  booking: { icon: Calendar, color: 'bg-blue-100 text-blue-600' },
  itinerary: { icon: MapPin, color: 'bg-purple-100 text-purple-600' },
  user: { icon: User, color: 'bg-green-100 text-green-600' },
  payment: { icon: DollarSign, color: 'bg-orange-100 text-orange-600' }
};

export function RecentActivity({ activities = defaultActivities }: RecentActivityProps) {
  return (
    <div className="bg-white rounded-xl p-6 shadow-sm border border-gray-100">
      <div className="mb-6">
        <h3 className="text-lg font-semibold text-gray-900 mb-1">Activité récente</h3>
        <p className="text-sm text-gray-500">Dernières actions sur la plateforme</p>
      </div>

      <div className="space-y-4">
        {activities.map((activity) => {
          const config = iconConfig[activity.type];
          const Icon = config.icon;
          
          return (
            <div key={activity.id} className="flex items-start gap-4 group">
              {/* Icon */}
              <div className={`${config.color} w-10 h-10 rounded-lg flex items-center justify-center flex-shrink-0`}>
                <Icon className="w-5 h-5" />
              </div>

              {/* Content */}
              <div className="flex-1 min-w-0">
                <p className="text-sm font-medium text-gray-900 mb-1">
                  {activity.title}
                </p>
                <p className="text-sm text-gray-600 mb-1">
                  {activity.description}
                </p>
                <p className="text-xs text-gray-500">
                  {activity.time}
                </p>
              </div>

              {/* Hover indicator */}
              <div className="opacity-0 group-hover:opacity-100 transition-opacity">
                <div className="w-2 h-2 rounded-full bg-indigo-500"></div>
              </div>
            </div>
          );
        })}
      </div>

      {/* View All Button */}
      <button className="w-full mt-6 py-2 text-sm font-medium text-indigo-600 hover:text-indigo-700 hover:bg-indigo-50 rounded-lg transition-colors">
        Voir toutes les activités
      </button>
    </div>
  );
}
