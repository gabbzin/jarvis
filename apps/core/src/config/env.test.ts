import { describe, expect, it } from 'vitest';
import { parseEnv } from './env';

const DATABASE_URL = 'postgres://u:p@localhost:5432/jarvis';

describe('parseEnv', () => {
  it('usa PORT 3000 e NODE_ENV development por padrão', () => {
    const env = parseEnv({ DATABASE_URL });
    expect(env.PORT).toBe(3000);
    expect(env.NODE_ENV).toBe('development');
  });

  it('lança dizendo que DATABASE_URL está faltando', () => {
    expect(() => parseEnv({})).toThrow(/DATABASE_URL/);
  });

  it('lança dizendo que PORT é inválida', () => {
    expect(() => parseEnv({ DATABASE_URL, PORT: 'abc' })).toThrow(/PORT/);
  });
});
