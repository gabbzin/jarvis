import 'reflect-metadata';
import { FastifyAdapter, type NestFastifyApplication } from '@nestjs/platform-fastify';
import { Test } from '@nestjs/testing';
import { HealthResponseSchema } from '@jarvis/contracts';
import request from 'supertest';
import { afterAll, beforeAll, describe, expect, it } from 'vitest';
import { AppModule } from '../src/app.module';
import { parseEnv } from '../src/config/env';

describe.skipIf(!process.env.DATABASE_URL)('GET /health (e2e)', () => {
  let app: NestFastifyApplication;

  beforeAll(async () => {
    const moduleRef = await Test.createTestingModule({
      imports: [AppModule.register(parseEnv(process.env))],
    }).compile();
    app = moduleRef.createNestApplication<NestFastifyApplication>(new FastifyAdapter());
    await app.init();
    await app.getHttpAdapter().getInstance().ready();
  });

  afterAll(async () => {
    await app?.close();
  });

  it('responde 200 com um HealthResponse válido', async () => {
    const res = await request(app.getHttpServer()).get('/health').expect(200);
    const body = HealthResponseSchema.parse(res.body);
    expect(body.db).toBe('up');
  });
});
