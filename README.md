# Prueba Técnica - Desarrollador de Finanzas

Aplicación web para la gestión de clientes y tickets de soporte.

## Repositorios

- **Backend + Infraestructura:** [prueba-imagine-apps](https://github.com/hendrikLopezBeyondOne/prueba-imagine-apps)
- **Frontend:** [prueba-imagine-apps-frontend](https://github.com/hendrikLopezBeyondOne/prueba-imagine-apps-frontend)

## Arquitectura

El proyecto sigue los principios SOLID y una arquitectura en capas:

```
backend/
├── app/
│   ├── config/          # Configuración de la aplicación
│   ├── controllers/     # Controladores HTTP (rutas)
│   ├── core/            # Dependencias y excepciones
│   ├── database/        # Configuración de base de datos
│   ├── models/          # Modelos de dominio (SQLAlchemy)
│   ├── repositories/    # Capa de acceso a datos
│   │   └── interfaces/  # Interfaces de repositorios (DIP)
│   ├── schemas/         # Schemas Pydantic
│   └── services/        # Lógica de negocio
│       └── interfaces/  # Interfaces de servicios (SRP)
├── tests/               # Pruebas automatizadas
└── alembic/             # Migraciones de base de datos

frontend/
├── src/
│   ├── components/      # Componentes React reutilizables
│   │   ├── common/      # Componentes comunes (Button, Input, etc.)
│   │   ├── customers/   # Componentes de clientes
│   │   └── tickets/     # Componentes de tickets
│   ├── pages/           # Páginas de la aplicación
│   ├── services/        # Servicios de API (Axios)
│   ├── hooks/           # Hooks personalizados
│   ├── types/           # Tipos TypeScript
│   └── styles/          # Estilos CSS
└── public/              # Archivos estáticos
```

## Tecnologías

- **Backend:** Python 3.11, FastAPI
- **Frontend:** React 18, TypeScript, Vite
- **Base de datos relacional:** PostgreSQL 15
- **Base de datos NoSQL:** MongoDB 7 (auditoría)
- **ORM:** SQLAlchemy 2.0
- **Migraciones:** Alembic
- **Contenedores:** Docker, Docker Compose

## Ejecución

### Con Docker (recomendado)

```bash
docker compose up
```

- **Frontend:** http://localhost:3000
- **Backend API:** http://localhost:8000
- **Documentación Swagger:** http://localhost:8000/docs

### Desarrollo local

1. Crear un entorno virtual:
```bash
cd backend
python -m venv venv
source venv/bin/activate  # Linux/Mac
# o
venv\Scripts\activate  # Windows
```

2. Instalar dependencias:
```bash
pip install -r requirements.txt
```

3. Configurar variables de entorno:
```bash
cp .env.example .env
```

4. Ejecutar la aplicación:
```bash
uvicorn app.main:app --reload
```

### Desarrollo local del Frontend

1. Instalar dependencias:
```bash
cd frontend
npm install
```

2. Configurar variables de entorno:
```bash
cp .env.example .env
```

3. Ejecutar el servidor de desarrollo:
```bash
npm run dev
```

## Pruebas Automatizadas

El proyecto incluye pruebas unitarias y de integración usando pytest.

### Ejecutar todas las pruebas

```bash
cd backend
pytest
```

### Ejecutar pruebas unitarias

```bash
cd backend
pytest tests/unit/
```

### Ejecutar pruebas de integración

```bash
cd backend
pytest tests/integration/
```

### Cobertura de pruebas

- **Pruebas unitarias:** Servicios de Customer, Ticket y Audit
- **Pruebas de integración:** Endpoints de la API REST (Customer, Ticket, Audit)

## API Endpoints

### Clientes

| Método | Endpoint | Descripción |
|--------|----------|-------------|
| GET | `/api/v1/customers/` | Listar todos los clientes |
| GET | `/api/v1/customers/{id}` | Obtener cliente por ID |
| POST | `/api/v1/customers/` | Crear nuevo cliente |
| PUT | `/api/v1/customers/{id}` | Actualizar cliente |
| DELETE | `/api/v1/customers/{id}` | Eliminar cliente |

### Tickets

| Método | Endpoint | Descripción |
|--------|----------|-------------|
| GET | `/api/v1/tickets/` | Listar todos los tickets |
| GET | `/api/v1/tickets/{id}` | Obtener ticket por ID |
| GET | `/api/v1/tickets/customer/{customer_id}` | Tickets por cliente |
| POST | `/api/v1/tickets/` | Crear nuevo ticket |
| PATCH | `/api/v1/tickets/{id}/status` | Actualizar estado del ticket |

### Auditoría (MongoDB)

| Método | Endpoint | Descripción |
|--------|----------|-------------|
| GET | `/api/v1/audit/` | Listar todos los logs de auditoría |
| GET | `/api/v1/audit/ticket/{ticket_id}` | Logs por ticket |
| GET | `/api/v1/audit/user/{user}` | Logs por usuario |
| GET | `/api/v1/audit/action/{action}` | Logs por acción |

## Estados de Tickets

- `pendiente` - Ticket recién creado
- `en_progreso` - Ticket en proceso de resolución
- `finalizado` - Ticket resuelto

## Estructura de Datos

### Cliente
- ID
- Nombre
- Correo electrónico
- Empresa
- Fecha de creación

### Ticket
- ID
- Cliente asociado
- Título
- Descripción
- Estado
- Fecha de creación

### Auditoría (MongoDB)
- ID
- Usuario
- Acción realizada
- ID del ticket
- Detalles
- Fecha y hora del evento

## CI/CD

El proyecto incluye pipelines de integración continua con GitHub Actions:

### Backend CI
- **Trigger:** Push o PR a `master`/`main` que afecte `backend/`
- **Pasos:**
  1. Instalación de dependencias Python
  2. Ejecución de Ruff (linter)
  3. Verificación de formato con Black
  4. Ejecución de pruebas con pytest

### Frontend CI
- **Trigger:** Push o PR a `master`/`main` que afecte `frontend/`
- **Pasos:**
  1. Instalación de dependencias Node.js
  2. Ejecución de ESLint
  3. Verificación de tipos con TypeScript
  4. Build de la aplicación

## Integración con Salesforce

El documento [salesforce.md](./salesforce.md) contiene la propuesta técnica para integrar esta solución con Salesforce, incluyendo:

- **Objetos de Salesforce:** Account, Contact, Case
- **Sincronización bidireccional** entre la API y Salesforce
- **Ejemplo de Apex Trigger** para sincronizar cambios de estado en Cases
- **Ejemplo de componente LWC** para visualizar tickets en Salesforce
- **Exposición mediante Experience Cloud** para portal de clientes
