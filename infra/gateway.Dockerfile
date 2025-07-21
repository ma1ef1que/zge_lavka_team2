FROM nginx:1.23-alpine

COPY gateway/nginx.conf /etc/nginx/conf.d/app.conf
