import { afterEach, describe, expect, it, vi } from 'vitest';
import type { Pool } from 'pg';
import { HealthService } from './health.service';

function poolFalso(query: () => Promise<unknown>): Pool {
  return { query } as unknown as Pool;
}

describe('HealthService', () => {
  afterEach(() => {
    vi.useRealTimers();
  });

  it('retorna ok quando o banco responde', async () => {
    const service = new HealthService(poolFalso(() => Promise.resolve({ rows: [] })));
    await expect(service.check()).resolves.toMatchObject({ status: 'ok', db: 'up' });
  });

  it('retorna degraded quando o banco falha', async () => {
    const service = new HealthService(poolFalso(() => Promise.reject(new Error('ECONNREFUSED'))));
    await expect(service.check()).resolves.toMatchObject({ status: 'degraded', db: 'down' });
  });

  it('retorna db down quando o banco passa de 1000 ms', async () => {
    vi.useFakeTimers();
    const service = new HealthService(
      poolFalso(() => new Promise((resolve) => setTimeout(resolve, 2000))),
    );
    const resultado = service.check();
    await vi.advanceTimersByTimeAsync(1000);
    await expect(resultado).resolves.toMatchObject({ db: 'down' });
  });
});
