import { z } from 'zod';

const EnvSchema = z.object({
  NODE_ENV: z.enum(['development', 'test', 'production']).default('development'),
  PORT: z.coerce.number().int().min(1).max(65535).default(3000),
  DATABASE_URL: z.string().min(1),
});

export type Env = z.infer<typeof EnvSchema>;

/** Token de injeção da configuração validada. */
export const ENV = Symbol('ENV');

/**
 * Valida as variáveis de ambiente. Falha cedo, com o nome de cada variável inválida,
 * pra o núcleo nunca subir com configuração errada.
 */
export function parseEnv(raw: Record<string, string | undefined>): Env {
  const result = EnvSchema.safeParse(raw);
  if (!result.success) {
    const problemas = result.error.issues
      .map((issue) => `${issue.path.join('.')}: ${issue.message}`)
      .join('; ');
    throw new Error(`Variáveis de ambiente inválidas: ${problemas}`);
  }
  return result.data;
}
