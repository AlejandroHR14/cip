import { useEffect, useState } from 'react';

type Health = { status: string };

export default function App() {
  const [apiStatus, setApiStatus] = useState<'checking' | 'online' | 'offline'>('checking');

  useEffect(() => {
    fetch('/api/v1/health')
      .then((response) => {
        if (!response.ok) throw new Error('API unavailable');
        return response.json() as Promise<Health>;
      })
      .then((data) => setApiStatus(data.status === 'ok' ? 'online' : 'offline'))
      .catch(() => setApiStatus('offline'));
  }, []);

  return (
    <main className="shell">
      <header className="topbar">
        <div className="brand-mark">C</div>
        <div>
          <div className="brand-title">Crypto Intelligence Platform</div>
          <div className="brand-subtitle">MARKET INTELLIGENCE WORKSPACE</div>
        </div>
        <span className="mode-pill">ANALYSIS MODE</span>
      </header>

      <section className="welcome">
        <p className="eyebrow">ITERATION 1 · FOUNDATION</p>
        <h1>Tu centro de inteligencia de mercado.</h1>
        <p className="intro">
          La plataforma está en construcción. Primero estableceremos una base confiable para datos,
          análisis y gestión del riesgo.
        </p>
      </section>

      <section className="status-grid" aria-label="Estado de infraestructura">
        <article className="panel status-card">
          <span className="label">Backend API</span>
          <strong className={`status ${apiStatus}`}>
            {apiStatus === 'checking'
              ? 'Verificando…'
              : apiStatus === 'online'
                ? 'Conectado'
                : 'Desconectado'}
          </strong>
          <span className="muted">FastAPI · /api/v1/health</span>
        </article>
        <article className="panel status-card">
          <span className="label">Trading execution</span>
          <strong className="status disabled">Deshabilitado</strong>
          <span className="muted">No hay órdenes reales habilitadas.</span>
        </article>
        <article className="panel status-card">
          <span className="label">Market data</span>
          <strong className="status pending">Pendiente</strong>
          <span className="muted">Se integra en la siguiente iteración.</span>
        </article>
      </section>

      <section className="panel roadmap">
        <div>
          <p className="eyebrow">ROADMAP</p>
          <h2>Construcción incremental</h2>
        </div>
        <ol>
          <li className="done">
            <span>01</span>
            <div>
              <b>Fundación del proyecto</b>
              <small>Repositorio, contenedores, API y frontend.</small>
            </div>
            <em>En curso</em>
          </li>
          <li>
            <span>02</span>
            <div>
              <b>Integración de mercado</b>
              <small>Velas históricas y streaming público de Binance.</small>
            </div>
          </li>
          <li>
            <span>03</span>
            <div>
              <b>Análisis técnico</b>
              <small>Indicadores, gráficos y scanner.</small>
            </div>
          </li>
          <li>
            <span>04</span>
            <div>
              <b>Noticias e inteligencia artificial</b>
              <small>Fuentes, sentimiento y análisis local.</small>
            </div>
          </li>
        </ol>
      </section>

      <footer>
        Modo de solo análisis · Las operaciones automatizadas no forman parte de esta versión.
      </footer>
    </main>
  );
}
