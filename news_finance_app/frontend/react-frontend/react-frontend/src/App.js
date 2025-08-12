import React, { useState } from 'react';
import PortfolioChart from './components/PortfolioChart';
import SectorChart from './components/SectorChart';
import NewsReport from './components/NewsReport';

function App() {
  const [page, setPage] = useState('portfolio');

  return (
    <div style={{ padding: '20px', fontFamily: 'sans-serif' }}>
      <h1>나만의 펀드</h1>
      <nav style={{ marginBottom: '20px' }}>
        <button onClick={() => setPage('portfolio')} style={{ marginRight: '10px' }}>
          포트폴리오 차트
        </button>
        <button onClick={() => setPage('news')}>
          뉴스/재무 보고서
        </button>
      </nav>
      {page === 'portfolio' && (
        <>
          <PortfolioChart />
          <SectorChart />
        </>
      )}
      {page === 'news' && <NewsReport />}
    </div>
  );
}

export default App;