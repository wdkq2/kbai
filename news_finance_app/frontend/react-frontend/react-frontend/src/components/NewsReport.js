import React, { useState } from 'react';

function NewsReport() {
  const [symbols, setSymbols] = useState('');
  const [report, setReport] = useState('');
  const [loading, setLoading] = useState(false);

  async function fetchReport() {
    setLoading(true);
    setReport('');
    const symbolList = symbols
      .split(',')
      .map((s) => s.trim())
      .filter((s) => s.length > 0);
    try {
      const res = await fetch('/api/news_report', {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({ symbols: symbolList }),
      });
      if (!res.ok) throw new Error('Failed to fetch report');
      const data = await res.json();
      setReport(data.summary || '요약을 생성하지 못했습니다.');
    } catch (err) {
      setReport('요약 생성에 실패했습니다.');
      console.error(err);
    } finally {
      setLoading(false);
    }
  }

  return (
    <div style={{ maxWidth: '600px' }}>
      <h3>뉴스/재무 보고서</h3>
      <p>종목 코드를 쉼표로 구분하여 입력하세요 (예: 005930, 035420).</p>
      <input
        type="text"
        value={symbols}
        onChange={(e) => setSymbols(e.target.value)}
        style={{ width: '100%', marginBottom: '10px' }}
      />
      <button onClick={fetchReport} disabled={loading || !symbols.trim()}>
        {loading ? '생성 중…' : '보고서 생성'}
      </button>
      {report && (
        <div style={{ marginTop: '20px', whiteSpace: 'pre-wrap' }}>
          <h4>요약</h4>
          <p>{report}</p>
        </div>
      )}
    </div>
  );
}

export default NewsReport;