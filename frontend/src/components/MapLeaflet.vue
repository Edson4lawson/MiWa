<template>
  <div class="map-leaflet-wrapper">
    <div class="map-container" ref="mapContainer"></div>
  </div>
</template>

<script setup>
import { ref, onMounted, onUnmounted, watch, defineProps } from 'vue';
import L from 'leaflet';
import 'leaflet/dist/leaflet.css';

const props = defineProps({
  days: {
    type: Array,
    required: true
  },
  activeDay: {
    type: Number,
    default: 1
  }
});

const mapContainer = ref(null);
let map = null;
let markersGroup = null;
let polyline = null;

const BENIN_CENTER = [7.0, 2.3];

const initMap = () => {
  if (!mapContainer.value) return;

  map = L.map(mapContainer.value, {
    center: BENIN_CENTER,
    zoom: 7,
    zoomControl: true
  });

  // Utiliser les tuiles CartoDB Dark Matter pour s'agencer au thème premium sombre de MiWa
  L.tileLayer('https://{s}.basemaps.cartocdn.com/dark_all/{z}/{x}/{y}{r}.png', {
    attribution: '&copy; <a href="https://www.openstreetmap.org/copyright">OpenStreetMap</a> contributors &copy; <a href="https://carto.com/attributions">CARTO</a>',
    subdomains: 'abcd',
    maxZoom: 20
  }).addTo(map);

  markersGroup = L.layerGroup().addTo(map);
  
  updateMap();
};

const updateMap = () => {
  if (!map || !markersGroup) return;

  // Vider les couches précédentes
  markersGroup.clearLayers();
  if (polyline) {
    map.removeLayer(polyline);
    polyline = null;
  }

  // Trouver les activités du jour actif
  const dayData = props.days.find(d => d.day === props.activeDay);
  if (!dayData) return;

  const points = [];
  const coordsList = [];

  // 1. Ajouter l'hôtel
  if (dayData.accommodation && dayData.accommodation.coords) {
    const acc = dayData.accommodation;
    points.push({
      coords: [acc.coords.lat, acc.coords.lng],
      title: `🏨 Hébergement : ${acc.name}`,
      desc: `Hôtel situé à ${acc.city}`,
      isHotel: true
    });
  }

  // 2. Ajouter les activités
  if (dayData.activities && dayData.activities.length > 0) {
    dayData.activities.forEach((act, index) => {
      // Trouver les coordonnées valides (gérer les deux formats d'API)
      const coords = act.coordinates || (act.activity && (act.activity.coordinates || {
        lat: act.activity.gps_lat,
        lng: act.activity.gps_lng
      }));

      if (coords && coords.lat && coords.lng) {
        points.push({
          coords: [coords.lat, coords.lng],
          title: `📍 ${act.time || 'Activité'} - ${act.title}`,
          desc: act.description || '',
          isHotel: false,
          index: index + 1
        });
      }
    });
  }

  if (points.length === 0) return;

  // Créer les marqueurs
  points.forEach((pt) => {
    const color = pt.isHotel ? '#10B981' : '#d98324'; // Vert émeraude pour l'hôtel, orange/ambre pour l'activité
    const markerText = pt.isHotel ? '🏨' : pt.index;

    const svgIcon = L.divIcon({
      className: 'custom-leaflet-marker',
      html: `
        <div style="
          background-color: ${color};
          width: 26px;
          height: 26px;
          border-radius: 50%;
          border: 2px solid white;
          box-shadow: 0 2px 8px rgba(0, 0, 0, 0.5);
          display: flex;
          align-items: center;
          justify-content: center;
          color: white;
          font-weight: bold;
          font-size: 11px;
        ">
          ${markerText}
        </div>
      `,
      iconSize: [26, 26],
      iconAnchor: [13, 13]
    });

    const popupContent = `
      <div style="font-family: sans-serif; padding: 4px; color: #1E293B;">
        <h4 style="margin: 0 0 4px 0; font-size: 12px; font-weight: bold; color: #0F172A;">${pt.title}</h4>
        <p style="margin: 0; font-size: 10px; color: #475569; line-height: 1.4;">${pt.desc}</p>
      </div>
    `;

    L.marker(pt.coords, { icon: svgIcon })
      .bindPopup(popupContent)
      .addTo(markersGroup);

    coordsList.push(pt.coords);
  });

  // Relier les étapes
  if (coordsList.length > 1) {
    polyline = L.polyline(coordsList, {
      color: '#d98324',
      weight: 3,
      opacity: 0.8,
      dashArray: '6, 6',
      lineJoin: 'round'
    }).addTo(map);
  }

  // Ajuster la vue de la carte
  const bounds = L.latLngBounds(coordsList);
  map.fitBounds(bounds, { padding: [50, 50] });
};

watch(() => props.activeDay, () => {
  updateMap();
});

watch(() => props.days, () => {
  updateMap();
}, { deep: true });

onMounted(() => {
  setTimeout(() => {
    initMap();
  }, 200);
});

onUnmounted(() => {
  if (map) {
    map.remove();
    map = null;
  }
});
</script>

<style scoped>
.map-leaflet-wrapper {
  width: 100%;
  height: 350px;
  border-radius: 18px;
  border: 1px solid rgba(255, 255, 255, 0.1);
  overflow: hidden;
  box-shadow: 0 4px 25px rgba(0, 0, 0, 0.4);
}

.map-container {
  width: 100%;
  height: 100%;
  z-index: 1;
}

:deep(.leaflet-popup-content-wrapper) {
  border-radius: 8px;
  background: white;
}

:deep(.leaflet-popup-tip) {
  background: white;
}
</style>
