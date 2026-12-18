import { Controller, Get, HttpStatus, Res } from '@nestjs/common';
import type { HealthResponse } from '@jarvis/contracts';
import type { FastifyReply } from 'fastify';
import { HealthService } from './health.service';

/** Única rota sem autenticação. Não devolve nada sensível. */
@Controller('health')
export class HealthController {
  constructor(private readonly health: HealthService) {}

  @Get()
  async get(@Res({ passthrough: true }) reply: FastifyReply): Promise<HealthResponse> {
    const result = await this.health.check();
    if (result.db === 'down') {
      reply.status(HttpStatus.SERVICE_UNAVAILABLE);
    }
    return result;
  }
}
