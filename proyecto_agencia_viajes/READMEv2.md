# Itinera v2

CRM sencillo para una agencia de viajes pequeña. Un asesor puede registrar
clientes y acompañantes, conservar interacciones, mover consultas por etapas,
programar seguimientos y consultar reportes.

## Alcance

Incluye clientes, acompañantes, interacciones, consultas, recordatorios,
reportes y autenticación. No incluye cotizaciones, precios, pagos, reservas,
integraciones externas, envío de mensajes, adjuntos, documentos de identidad,
multi-tenant, roles, microservicios, aplicación móvil, chat ni inteligencia
artificial. La IA queda para una posible versión 2 posterior porque el MVP debe
ser determinista, local y fácil de probar.

## Arquitectura

```mermaid
flowchart LR
  React --> Routes[FastAPI routes]
  Routes --> Services[Application services]
  Services --> Rules[Domain rules]
  Repositories[SQLAlchemy repositories] -.implements ports.-> Services
  Routes --> Repositories
```

El backend está organizado por dominio: `auth`, `users`, `clients`,
`interactions`, `inquiries`, `reminders`, `reports` y `core`. La capa de
presentación no usa un router central: cada módulo mantiene su propio
`routes.py` para adaptar HTTP, `schemas.py` para validar contratos y
`dependencies.py` cuando necesita dependencias de FastAPI. Los servicios
coordinan casos de uso; las reglas son puras; los repositorios concentran
SQLAlchemy. `main.py` únicamente compone y registra esos routers.

No hay tablas asociativas porque todas las relaciones son uno a muchos. Las
interacciones pertenecen al cliente, no a una consulta, porque permiten medir
falta de contacto incluso cuando el cliente no tiene una consulta abierta.

## Seguridad

- bcrypt para contraseñas.
- JWT en cookie `HttpOnly`, `SameSite=Lax` y `Secure` configurable.
- No se usa `localStorage` ni `sessionStorage`.
- Todas las rutas, excepto login y health, requieren sesión.
- No existen roles ni administración de usuarios por HTTP.
- El script `scripts/create_user.py` es el único flujo de creación de cuentas.
- CORS acepta solamente `CORS_ORIGIN`.
- Los errores internos se registran sin exponer trazas.

El JWT es stateless y no puede revocarse antes de expirar. No hay límite de
intentos de login en este MVP. La búsqueda parcial no usa `pg_trgm`.

## Flujo de autenticación

1. `POST /api/auth/login` valida usuario y contraseña.
2. La API escribe `access_token` como cookie HttpOnly.
3. El navegador envía la cookie automáticamente con `credentials: include`.
4. `get_current_user` valida firma, issuer, audience, expiración y usuario activo.
5. `POST /api/auth/logout` elimina la cookie.

## Endpoints principales

- `POST /api/auth/login`, `POST /api/auth/logout`
- `GET/POST /api/clients`, `GET/PATCH /api/clients/{id}`
- `GET/POST /api/clients/{id}/companions`
- `GET/POST /api/clients/{id}/interactions`
- `GET/POST /api/inquiries`
- `PATCH /api/inquiries/{id}/stage`
- `GET /api/inquiries/without-contact`
- `GET/POST /api/reminders/due`
- `PATCH /api/reminders/{id}/complete`
- `GET /api/reports/inquiries-by-month?year=2026`
- `GET /api/reports/conversion?date_from=2026-01-01&date_to=2026-12-31`
- `GET /api/reports/inactive-clients`

Las etapas posibles son `NEW`, `FOLLOWING_UP`, `WON` y `LOST`. El read de una
consulta incluye `next_stages`.

## SOLID, SRP y DRY

- **SRP:** `routes.py` traduce HTTP, `services.py` coordina casos de uso,
  `rules.py` valida transiciones y `repository.py` persiste.
- **OCP:** las reglas y puertos permiten reemplazar repositorios sin cambiar
  servicios.
- **LSP:** los tests pueden usar repositorios en memoria con la misma interfaz.
- **ISP:** los puertos están separados por agregado.
- **DIP:** la composición se realiza en `container.py` y `main.py`.
- **DRY:** `InputSchema`, `allowed_next_stages`, configuración central y
  repositorios evitan repetir validaciones y acceso a datos.

## Decisiones y supuestos

- Un cliente sin interacciones usa la fecha de creación de la consulta como
  referencia conceptual de falta de contacto; la consulta SQL considera la
  ausencia de interacciones recientes.
- La conversión usa `updated_at` cuando una consulta pasa a `WON` o `LOST`.
- Los reportes por periodo reciben `date_from` y `date_to`.
- El reporte mensual recibe `year` y siempre devuelve los doce meses.
- Las tablas se crean con Alembic, nunca con `create_all`.

## Ejecución

```powershell
docker compose up -d db
cd backend
python -m venv .venv
.venv\Scripts\pip install -r requirements.txt
Copy-Item .env.example .env
.venv\Scripts\alembic upgrade head
.venv\Scripts\python scripts/create_user.py admin "cambia-esta-clave"
.venv\Scripts\uvicorn app.main:app --reload
```

En otra terminal:

```powershell
cd frontend
npm install
npm run dev
```

Pruebas:

```powershell
cd backend
.venv\Scripts\python -m pytest
cd ..\frontend
npm test
npm run build
```

## Variables de entorno

`JWT_SECRET`, `JWT_EXPIRATION`, `DATABASE_URL`,
`REMINDER_DAYS_WITHOUT_CONTACT`, `INACTIVE_CLIENT_MONTHS`, `COOKIE_SECURE`,
`CORS_ORIGIN` y `BCRYPT_ROUNDS` están documentadas en
`backend/.env.example`. En producción `JWT_SECRET` debe ser aleatoria y
`COOKIE_SECURE=true`.

## Limitaciones y roadmap

El MVP no incluye rate limiting, revocación de JWT, paginación ni búsqueda
trigram. La versión 2 puede añadir pruebas de integración con PostgreSQL
efímero, rate limiting, observabilidad, paginación, despliegue automatizado y
una evaluación separada de IA sin contaminar el dominio actual.
