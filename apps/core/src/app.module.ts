import { type DynamicModule, Global, Module } from '@nestjs/common';
import { ENV, type Env } from './config/env';
import { HealthModule } from './health/health.module';

@Global()
@Module({})
class EnvModule {
  static register(env: Env): DynamicModule {
    return {
      module: EnvModule,
      providers: [{ provide: ENV, useValue: env }],
      exports: [ENV],
    };
  }
}

@Module({})
export class AppModule {
  /** Recebe a configuração já validada, pra main.ts e os testes montarem o app igual. */
  static register(env: Env): DynamicModule {
    return {
      module: AppModule,
      imports: [EnvModule.register(env), HealthModule],
    };
  }
}
