FROM composer:2 AS vendor
WORKDIR /app
COPY composer.json composer.lock ./
RUN composer install --no-dev --no-scripts --prefer-dist --optimize-autoloader || true

FROM php:8.2-fpm-alpine
RUN apk add --no-cache nginx supervisor && docker-php-ext-install pdo_mysql opcache
WORKDIR /var/www/html
COPY --from=vendor /app/vendor ./vendor
RUN addgroup -g 1000 appgroup && adduser -u 1000 -G appgroup -s /bin/sh -D appuser && chown -R appuser:appgroup /var/www/html /var/lib/nginx /var/log/nginx
USER appuser
EXPOSE 8080
CMD ["php-fpm"]
