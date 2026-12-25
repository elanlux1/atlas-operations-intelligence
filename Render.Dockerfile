FROM node:24-bookworm-slim AS ui
WORKDIR /app
COPY frontend/package*.json ./
RUN npm ci --ignore-scripts --no-audit --no-fund
COPY frontend/tsconfig.json .
COPY frontend/src src
RUN npm run check && ATLAS_HOSTED=1 node dist/demo.js > index.html && sed -i 's/Local workspace/Atlas workspace/g;s/local demo/Atlas demo/g;s/local simulation/hosted simulation/g;s/Local simulation/Hosted simulation/g' index.html dist/client.js

FROM python:3.12-slim-bookworm
ENV PYTHONDONTWRITEBYTECODE=1 PATH="/usr/lib/postgresql/15/bin:$PATH"
RUN apt-get update && DEBIAN_FRONTEND=noninteractive apt-get install -y --no-install-recommends postgresql-15 && rm -rf /var/lib/apt/lists/*
WORKDIR /app
COPY backend/requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt && pip check
COPY backend/ deploy/ ./
COPY --from=ui /app/index.html /app/dist/client.js /ui/
COPY --chown=postgres:postgres project_workspace/ /sources/project_workspace/
RUN chmod 700 /sources/project_workspace && python guest_pages.py /sources /ui/guest
CMD ["sh","start.sh"]
