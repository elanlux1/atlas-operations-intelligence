FROM node:24-bookworm-slim AS build
WORKDIR /app
COPY package*.json ./
RUN npm ci --ignore-scripts --no-audit --no-fund
COPY tsconfig.json .
COPY src src
RUN npm run check && npm prune --omit=dev --ignore-scripts --no-audit --no-fund

FROM build AS render
RUN node dist/demo.js > /app/index.html

FROM scratch AS demo
COPY --from=render /app/index.html /app/dist/client.js /

FROM node:24-bookworm-slim
WORKDIR /app
ENV NODE_ENV=production
COPY --from=build /app/node_modules node_modules
COPY --from=build /app/dist/server.js /app/dist/search-preview.js /app/dist/start.js /app/package.json ./
USER node
CMD ["node", "start.js"]
