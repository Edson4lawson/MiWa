<template>
  <div class="miwa-velto-chart h-full w-full relative">
    <Bar :data="chartData" :options="chartOptions" />
  </div>
</template>

<script setup>
import { Bar } from 'vue-chartjs';
import {
  Chart as ChartJS,
  CategoryScale,
  LinearScale,
  BarElement,
  PointElement,
  LineElement,
  Title,
  Tooltip,
  Legend,
  Filler
} from 'chart.js';

ChartJS.register(
  CategoryScale,
  LinearScale,
  BarElement,
  PointElement,
  LineElement,
  Title,
  Tooltip,
  Legend,
  Filler
);

const props = defineProps({
  data: {
    type: Array,
    default: () => [
      { name: '20 Sun', val: 4500 },
      { name: '21 Mon', val: 5200 },
      { name: '22 Tue', val: 6800 },
      { name: '23 Wed', val: 5900 },
      { name: '24 Thu', val: 8400 },
      { name: '25 Fri', val: 9100 },
      { name: '26 Sat', val: 7800 },
      { name: '27 Sun', val: 8200 },
      { name: '28 Mon', val: 6400 },
      { name: '29 Tue', val: 5100 },
      { name: '30 Wed', val: 6900 },
      { name: '31 Thu', val: 7200 }
    ]
  }
});

const chartData = {
  labels: props.data.map(d => d.name),
  datasets: [
    {
      type: 'line',
      label: 'Performance Line',
      data: props.data.map(d => d.val),
      borderColor: '#10B981',
      borderWidth: 2,
      borderDash: [5, 5],
      tension: 0.4,
      pointRadius: 4,
      pointBackgroundColor: '#10B981',
      pointBorderColor: '#fff',
      pointBorderWidth: 2,
      fill: true,
      backgroundColor: 'rgba(16, 185, 129, 0.03)',
      order: 1
    },
    {
      type: 'bar',
      label: 'Activity Base',
      data: props.data.map(d => d.val + 1000), // Slightly offset bars for background effect
      backgroundColor: '#F8FAFC',
      hoverBackgroundColor: '#F1F5F9',
      borderRadius: 8,
      barThickness: 36,
      order: 2
    }
  ]
};

const chartOptions = {
  responsive: true,
  maintainAspectRatio: false,
  plugins: {
    legend: { display: false },
    tooltip: {
      backgroundColor: '#0F172A',
      titleFont: { family: 'Plus Jakarta Sans', size: 12, weight: '800' },
      bodyFont: { family: 'Plus Jakarta Sans', size: 12, weight: '600' },
      padding: 12,
      cornerRadius: 12,
      displayColors: false
    }
  },
  scales: {
    x: {
      grid: { display: false },
      border: { display: false },
      ticks: { 
        color: '#94A3B8', 
        font: { family: 'Plus Jakarta Sans', size: 11, weight: '700' }, 
        padding: 20 
      }
    },
    y: {
      display: false, // Velto style has hidden Y axis for main chart
      grid: { display: false }
    }
  }
};
</script>

<style scoped>
.miwa-velto-chart {
  padding-top: 10px;
}
</style>
