import React, { useEffect, useState } from 'react';
import { Bar } from 'react-chartjs-2';
import { Chart, BarElement, CategoryScale, LinearScale, Tooltip, Legend } from 'chart.js';

// Register bar chart components
Chart.register(BarElement, CategoryScale, LinearScale, Tooltip, Legend);

function SectorChart() {
  const [chartData, setChartData] = useState(null);

  useEffect(() => {
    async function loadData() {
      try {
        const res = await fetch('/api/holdings');
        if (!res.ok) throw new Error('Failed to load holdings');
        const data = await res.json();
        const labels = Object.keys(data.sector_distribution);
        const values = Object.values(data.sector_distribution);
        setChartData({
          labels,
          datasets: [
            {
              label: '섹터 비중 (%)',
              data: values,
              backgroundColor: 'rgba(255, 99, 132, 0.6)',
              borderColor: 'rgba(255, 99, 132, 1)',
              borderWidth: 1,
            },
          ],
        });
      } catch (err) {
        console.error(err);
      }
    }
    loadData();
  }, []);

  if (!chartData) {
    return <p>섹터 데이터를 불러오는 중입니다…</p>;
  }

  const options = {
    scales: {
      y: {
        beginAtZero: true,
        max: 100,
      },
    },
  };

  return (
    <div style={{ maxWidth: '600px', marginBottom: '30px' }}>
      <h3>섹터 비중</h3>
      <Bar data={chartData} options={options} />
    </div>
  );
}

export default SectorChart;