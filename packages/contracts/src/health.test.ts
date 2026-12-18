import { describe, expect, it } from 'vitest';
import { HealthResponseSchema } from './health.js';

const valido = { status: 'ok', version: '0.1.0', uptimeSeconds: 3, db: 'up' } as const;

describe('HealthResponseSchema', () => {
  it('aceita um health válido', () => {
    expect(() => HealthResponseSchema.parse(valido)).not.toThrow();
  });

  it('rejeita db desconhecido', () => {
    expect(HealthResponseSchema.safeParse({ ...valido, db: 'maybe' }).success).toBe(false);
  });

  it('rejeita uptime negativo', () => {
    expect(HealthResponseSchema.safeParse({ ...valido, uptimeSeconds: -1 }).success).toBe(false);
  });
});
