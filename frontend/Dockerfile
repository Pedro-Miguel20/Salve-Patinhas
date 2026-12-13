
FROM node:26.15.0-slim AS base

WORKDIR /frontend

RUN npm install --global pnpm@12 \
    && npm cache clean --force

COPY package.json pnpm-lock.yaml pnpm-workspace.yaml ./

RUN --mount=type=cache,id=pnpm,target=/var/cache/pnpm \
    pnpm install --store-dir /var/cache/pnpm --frozen-lockfile

COPY . .

FROM debian:trixie-slim AS development

ENV NODE_ENV=development

RUN apt-get update \
    && apt-get install -y --no-install-recommends \
        libatomic1 \
    && rm -rf /var/lib/apt/lists/*

RUN groupadd --gid 1001 nodejs \
    && useradd --uid 1001 --gid nodejs --shell /bin/bash --create-home nextjs

COPY --from=base /usr/local/ /usr/local/
COPY --from=base --chown=nextjs:nodejs /frontend /frontend


USER nextjs
ENTRYPOINT []
WORKDIR /frontend

CMD ["pnpm", "run", "dev", "-p", "8000"]