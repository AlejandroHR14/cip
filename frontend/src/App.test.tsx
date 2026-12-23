import { cleanup, render, screen } from '@testing-library/react';
import { afterEach, describe, expect, it, vi } from 'vitest';

import App from './App';

afterEach(() => {
  cleanup();
  vi.unstubAllGlobals();
});

describe('App API status', () => {
  it('shows the checking state while the health request is pending', () => {
    vi.stubGlobal(
      'fetch',
      vi.fn(() => new Promise<Response>(() => undefined)),
    );

    render(<App />);

    expect(screen.getByText('Verificando…')).toHaveClass('checking');
    expect(fetch).toHaveBeenCalledWith('/api/v1/health');
  });

  it('shows the online state after a successful health response', async () => {
    vi.stubGlobal(
      'fetch',
      vi.fn(async () => new Response(JSON.stringify({ status: 'ok' }), { status: 200 })),
    );

    render(<App />);

    expect(await screen.findByText('Conectado')).toHaveClass('online');
  });

  it('shows the offline state when the health request fails', async () => {
    vi.stubGlobal(
      'fetch',
      vi.fn(async () => Promise.reject(new Error('network unavailable'))),
    );

    render(<App />);

    expect(await screen.findByText('Desconectado')).toHaveClass('offline');
  });
});
