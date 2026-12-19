# Despliegue
1. `cp .env.example .env` y cambia las claves.
2. `docker compose up -d --build`
3. Administrador: `docker compose exec app python manage.py createsuperuser`
4. AWS: EC2 con Ubuntu, Docker y Jenkins; puertos 80 y 443 abiertos, 22 y 8080 solo para tu IP. Pon la IP o dominio en ALLOWED_HOSTS y CSRF_ORIGINS.
5. Jenkins: credencial "Secret file" `minimarket-env` con tu `.env`; Pipeline desde este repositorio, rama main.
