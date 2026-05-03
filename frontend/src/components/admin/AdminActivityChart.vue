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
      label: 'Volume de Transactions',
      data: props.data.map(d => d.val),
      borderColor: '#2D9CDB',
      borderWidth: 3,
      tension: 0.5,
      pointRadius: 6,
      pointHoverRadius: 8,
      pointBackgroundColor: '#2D9CDB',
      pointBorderColor: 'rgba(255,255,255,0.8)',
      pointBorderWidth: 3,
      fill: true,
      backgroundColor: 'rgba(45, 156, 219, 0.05)',
      order: 1
    },
    {
      type: 'bar',
      label: 'Activité Globale',
      data: props.data.map(d => d.val * 1.1),
      backgroundColor: 'rgba(255,255,255,0.02)',
      hoverBackgroundColor: 'rgba(255,255,255,0.05)',
      borderRadius: 16,
      barThickness: 40,
      order: 2
    }
  ]
};

const chartOptions = {
  responsive: true,
  maintainAspectRatio: false,
  layout: {
    padding: { top: 20 }
  },
  plugins: {
    legend: { display: false },
    tooltip: {
      backgroundColor: 'rgba(2, 6, 23, 0.95)',
      borderColor: 'rgba(255, 255, 255, 0.1)',
      borderWidth: 1,
      titleFont: { family: 'Outfit', size: 13, weight: '800' },
      bodyFont: { family: 'Plus Jakarta Sans', size: 12, weight: '700' },
      padding: 16,
      cornerRadius: 16,
      displayColors: false,
      usePointStyle: true,
      callbacks: {
        label: (context) => ` ${context.parsed.y} XOF`
      }
    }
  },
  scales: {
    x: {
      grid: { display: false },
      border: { display: false },
      ticks: { 
        color: '#64748B', 
        font: { family: 'Plus Jakarta Sans', size: 10, weight: '800' }, 
        padding: 20 
      }
    },
    y: {
      display: false,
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
