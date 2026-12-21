# Container example

For Next.js, enable output: 'standalone' in next.config and verify the build
produces .next/standalone. Include public only when the project has it.
Use a supported Node version and pin the image digest in the target repository.

~~~dockerfile
FROM node:22-alpine AS build
WORKDIR /app
COPY package*.json ./
RUN npm ci
COPY . .
RUN npm run build

FROM node:22-alpine AS runtime
WORKDIR /app
ENV NODE_ENV=production PORT=3000 HOSTNAME=0.0.0.0
COPY --from=build --chown=node:node /app/.next/standalone ./
COPY --from=build --chown=node:node /app/.next/static ./.next/static
# Add public if present: COPY --from=build --chown=node:node /app/public ./public
USER node
EXPOSE 3000
HEALTHCHECK --interval=30s --timeout=3s CMD node -e "fetch('http://127.0.0.1:3000/api/health').then(r=>process.exit(r.ok?0:1)).catch(()=>process.exit(1))"
CMD ["node", "server.js"]
~~~

Implement the health route first. Exclude .env*, .git, node_modules and build
output in .dockerignore; supply runtime secrets through the environment.
For static React, serve the build output with a non root static server and
configure an SPA fallback only if client routing requires it. Test health,
deep links, restart and missing required configuration locally. Record image
digest and commit; do not push or deploy without authorization.
