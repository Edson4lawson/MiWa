<template>
  <div class="h-64">
    <canvas ref="chartCanvas"></canvas>
  </div>
</template>

<script setup>
import { ref, onMounted } from 'vue'

const chartCanvas = ref(null)

onMounted(() => {
  // Données de test pour le graphique
  const data = {
    labels: ['Lun', 'Mar', 'Mer', 'Jeu', 'Ven', 'Sam', 'Dim'],
    datasets: [
      {
        label: 'Réservations',
        data: [12, 19, 3, 5, 2, 3, 9],
        borderColor: 'rgb(59, 130, 246)',
        backgroundColor: 'rgba(59, 130, 246, 0.1)',
        tension: 0.4
      },
      {
        label: 'Itinéraires',
        data: [5, 8, 12, 15, 18, 20, 14],
        borderColor: 'rgb(168, 85, 247)',
        backgroundColor: 'rgba(168, 85, 247, 0.1)',
        tension: 0.4
      }
    ]
  }

  // Configuration simple du graphique
  const ctx = chartCanvas.value.getContext('2d')
  
  // Dessin simple du graphique (remplacer par Chart.js si disponible)
  drawSimpleChart(ctx, data)
})

const drawSimpleChart = (ctx, data) => {
  const canvas = ctx.canvas
  const width = canvas.width = canvas.offsetWidth
  const height = canvas.height = canvas.offsetHeight
  
  ctx.clearRect(0, 0, width, height)
  
  // Dessin simplifié
  ctx.strokeStyle = '#3B82F6'
  ctx.lineWidth = 2
  ctx.beginPath()
  
  const points = data.datasets[0].data
  const maxValue = Math.max(...points)
  const xStep = width / (points.length - 1)
  
  points.forEach((value, index) => {
    const x = index * xStep
    const y = height - (value / maxValue) * height * 0.8
    
    if (index === 0) {
      ctx.moveTo(x, y)
    } else {
      ctx.lineTo(x, y)
    }
  })
  
  ctx.stroke()
}
</script>
