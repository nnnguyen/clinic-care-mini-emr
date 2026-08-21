FROM node:20-slim

WORKDIR /app

# Install build dependencies for some npm packages if needed
RUN apt-get update && apt-get install -y \
    python3 \
    make \
    g++ \
    && rm -rf /var/lib/apt/lists/*

COPY package.json ./
RUN npm install && npx nuxt prepare && npm cache clean --force

COPY . .

RUN npm run build

ENV NUXT_HOST=0.0.0.0
ENV PORT=3000

EXPOSE 3000

CMD ["node", ".output/server/index.mjs"]
