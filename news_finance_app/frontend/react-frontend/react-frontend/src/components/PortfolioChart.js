import React, { useEffect, useState } from 'react';
import { Pie } from 'react-chartjs-2';
import { Chart, ArcElement, Tooltip, Legend } from 'chart.js';

// Register necessary chart.js components
Chart.register(ArcElement, Tooltip, Legend);

function PortfolioChart() {
  const [chartData, setChartData] = useState(null);

  useEffect(() => {
    async function loadHoldings() {
      try {
        const res = await fetch('/api/holdings');
        if (!res.ok) throw new Error('Failed to load holdings');
        const data = await res.json();
        const labels = data.holdings.map((h) => h.symbol);
        const values = data.holdings.map((h) => h.value || 0);
        setChartData({
          labels,
          datasets: [
            {
              label: '종목 비중',
              data: values,
              backgroundColor: [
                'rgba(54, 162, 235, 0.7)',
                'rgba(255, 99, 132, 0.7)',
                'rgba(255, 206, 86, 0.7)',
                'rgba(75, 192, 192, 0.7)',
                'rgba(153, 102, 255, 0.7)',
                'rgba(255, 159, 64, 0.7)',
              ],
              borderColor: 'rgba(255, 255, 255, 1)',
              borderWidth: 1,
            },
          ],
        });
      } catch (err) {
        console.error(err);
      }
    }
    loadHoldings();
  }, []);

  if (!chartData) {
    return <p>포트폴리오 데이터를 불러오는 중입니다…</p>;
  }

  return (
    <div style={{ maxWidth: '600px', marginBottom: '30px' }}>
      <h3>종목 비중</h3>
      <Pie data={chartData} />
    </div>
  );
}

export default PortfolioChart;