FROM node:26.15.0-slim AS base

WORKDIR /frontend

RUN npm install --global pnpm@12 \
    && npm cache clean --force

COPY package.json pnpm-lock.yaml pnpm-workspace.yaml ./

# ---------- todas as deps (dev + prod) ----------
FROM base AS deps

RUN --mount=type=cache,id=pnpm,target=/var/cache/pnpm \
    pnpm install --store-dir /var/cache/pnpm --frozen-lockfile

# ---------- só deps de produção ----------
FROM base AS prod-deps

RUN --mount=type=cache,id=pnpm,target=/var/cache/pnpm \
    pnpm install --store-dir /var/cache/pnpm --frozen-lockfile --prod

# ---------- código + build ----------
FROM deps AS build

COPY . .
RUN pnpm run build

# ---------- development ----------
FROM debian:trixie-slim AS development

ENV NODE_ENV=development

RUN apt-get update \
    && apt-get install -y --no-install-recommends libatomic1 \
    && rm -rf /var/lib/apt/lists/*

RUN groupadd --gid 1001 nodejs \
    && useradd --uid 1001 --gid nodejs --shell /bin/bash --create-home nextjs

COPY --from=base /usr/local/ /usr/local/
COPY --from=build --chown=nextjs:nodejs /frontend /frontend

USER nextjs
ENTRYPOINT []
WORKDIR /frontend

CMD ["pnpm", "run", "dev", "-p", "8000"]

# ---------- production ----------
FROM debian:trixie-slim AS production

ENV NODE_ENV=production

RUN apt-get update \
    && apt-get install -y --no-install-recommends libatomic1 \
    && rm -rf /var/lib/apt/lists/*

RUN groupadd --gid 1001 nodejs \
    && useradd --uid 1001 --gid nodejs --shell /bin/bash --create-home nextjs

COPY --from=base /usr/local/ /usr/local/

WORKDIR /frontend

COPY --from=prod-deps --chown=nextjs:nodejs /frontend/node_modules ./node_modules
COPY --from=base --chown=nextjs:nodejs /frontend /frontend

USER nextjs
ENTRYPOINT []

CMD ["pnpm", "run", "start", "-p", "8000"]