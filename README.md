# Finance Analytics

Proyecto Django para descargar precios historicos, calcular indicadores tecnicos y analizar activos financieros desde un dashboard web.

## Stack

- Django
- MySQL en produccion
- SQLite opcional para desarrollo local
- yfinance como primer proveedor de datos
- pandas, numpy y Plotly para calculos y visualizacion
- Gunicorn + Nginx para despliegue
- Celery preparado para crecer a jobs asincronos

## Instalacion local

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
cp .env.example .env
```

Para desarrollo rapido con SQLite:

```bash
printf '\nDB_ENGINE=sqlite\nDEBUG=True\n' >> .env
python manage.py migrate
python manage.py refresh_asset --symbol XLK --period max
python manage.py runserver
```

Abre `http://127.0.0.1:8000`.

## MySQL

Configura estas variables en `.env` o en el entorno del servidor:

```env
DB_ENGINE=mysql
DB_NAME=finance
DB_USER=finance_user
DB_PASSWORD=change-this-password
DB_HOST=127.0.0.1
DB_PORT=3306
```

Despues ejecuta:

```bash
python manage.py migrate
python manage.py refresh_asset --symbol XLK --period max
```

## Comandos de datos

```bash
python manage.py sync_prices --symbol XLK --period max
python manage.py compute_indicators --symbol XLK
python manage.py refresh_asset --symbol XLK --period max
python manage.py refresh_all --period 1mo
```

`refresh_asset` descarga precios y calcula indicadores. Los comandos son idempotentes: actualizan por `asset + date` y no duplican registros.

## Cron inicial

Ejemplo para refrescar activos cada dia habil a las 18:30 hora del servidor:

```cron
30 18 * * 1-5 cd /var/www/finance && . .venv/bin/activate && python manage.py refresh_all --period 5d >> /var/log/finance-refresh.log 2>&1
```

## Gunicorn + Nginx

Gunicorn:

```bash
gunicorn config.wsgi:application --bind 127.0.0.1:8000
```

Nginx debe servir `staticfiles/` y hacer proxy a Gunicorn. Antes de desplegar:

```bash
python manage.py collectstatic
```

## Tests

```bash
pytest
```
