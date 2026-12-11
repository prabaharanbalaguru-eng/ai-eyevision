FROM node:22-alpine
WORKDIR /app
COPY package.json tsconfig.json next-env.d.ts ./
RUN npm install
COPY app ./app
RUN npm run build
EXPOSE 3000
CMD ["npm","run","start"]
