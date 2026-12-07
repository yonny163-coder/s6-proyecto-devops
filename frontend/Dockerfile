
# Imagen base de Nginx
FROM nginx:alpine

# Copiar la página web al servidor Nginx
COPY src/ /usr/share/nginx/html/

# Copiar la configuración del servidor
COPY nginx.conf /etc/nginx/conf.d/default.conf

# Puerto web
EXPOSE 80
