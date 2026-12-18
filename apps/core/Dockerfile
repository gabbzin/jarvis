# syntax=docker/dockerfile:1

# ---- build: instala o monorepo e compila o core e suas dependências ----
FROM node:26-slim AS build
WORKDIR /repo
RUN npm install -g pnpm@12.30.1
COPY pnpm-lock.yaml pnpm-workspace.yaml package.json tsconfig.base.json ./
COPY packages ./packages
COPY apps/core ./apps/core
RUN pnpm install --frozen-lockfile
RUN pnpm --filter "@jarvis/core..." build
# Gera uma pasta só com o core e as dependências de produção
RUN pnpm --filter @jarvis/core deploy --prod /out

# ---- runtime ----
FROM node:26-slim AS runtime
ENV NODE_ENV=production
WORKDIR /app
COPY --from=build --chown=node:node /out ./
USER node
EXPOSE 3000
HEALTHCHECK --interval=10s --timeout=3s --start-period=10s --retries=3 \
  CMD node -e "fetch('http://127.0.0.1:'+(process.env.PORT||3000)+'/health').then(r=>process.exit(r.ok?0:1)).catch(()=>process.exit(1))"
CMD ["node", "dist/main.js"]
