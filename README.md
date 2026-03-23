# FIWARE Warehouse Management System - Práctica 2

Sistema web inteligente de gestión de almacenes que integra **FIWARE NGSIv2** con suscripciones en tiempo real, notificaciones bidireccionales y visualización 3D.

## 🎯 Características Principales

- **Gestión de Entidades**: Empleados, Tiendas, Productos, Estanterías e Inventario
- **Suscripciones NGSIv2**: Notificaciones automáticas en tiempo real
- **WebSocket (Socket.IO)**: Comunicación bidireccional cliente-servidor
- **Multi-idioma**: Soporte ES/EN
- **Dark/Light Mode**: Preferencias visuales persistentes
- **Mapas interactivos**: Leaflet.js para geolocalización
- **Visualización 3D**: Three.js para virtual tour de almacenes
- **Proveedores de Contexto**: Temperatura, humedad y tweets desde tutorial container

## 🏗️ Arquitectura

```
┌─────────────────────┐
│   CLIENTE (Browser) │ ← HTML/CSS/JS + Leaflet + Three.js
│  Leaflet + Three.js │
└──────────┬──────────┘
           │ HTTP/WebSocket
           ↓
┌─────────────────────────────────────────┐
│  SERVIDOR (Flask + Flask-SocketIO)      │
│  ├─ API REST /api/*                     │
│  ├─ Webhook /notify (Orion)             │
│  └─ Socket.IO events                    │
└──────────┬──────┬──────────────────────┘
           │      │
      HTTP │      │ HTTP
           ↓      ↓
    ┌──────────────────────┐
    │ Orion (1026)         │ ← NGSI-v2 Context Broker
    ├──────────────────────┤
    │ MongoDB (27017)      │ ← Persistencia
    ├──────────────────────┤
    │ Tutorial (3000)      │ ← Context Providers
    └──────────────────────┘
```

## 🚀 Inicio Rápido

### Requisitos
- Docker & Docker Compose v3.8+
- Python 3.9+ (para desarrollo local)
- Git

### Instalación

```bash
# Clonar repositorio
git clone https://github.com/tu-usuario/practica2-fiware.git
cd practica2-fiware

# Construir e iniciar contenedores
docker-compose up -d

# Verificar servicios
docker-compose ps
```

### Acceso

- **Aplicación**: http://localhost:5000
- **Orion**: http://localhost:1026/version
- **MongoDB**: localhost:27017
- **Tutorial**: http://localhost:3000

## 📋 Endpoints API

### Empleados
```
GET    /api/employees              # Listar todos
POST   /api/employees              # Crear
GET    /api/employees/<id>         # Obtener uno
PATCH  /api/employees/<id>         # Actualizar
DELETE /api/employees/<id>         # Eliminar
```

### Tiendas
```
GET    /api/stores                 # Listar todos
POST   /api/stores                 # Crear
GET    /api/stores/<id>            # Obtener uno
PATCH  /api/stores/<id>            # Actualizar
DELETE /api/stores/<id>            # Eliminar
```

### Productos
```
GET    /api/products               # Listar todos
POST   /api/products               # Crear
GET    /api/products/<id>          # Obtener uno
PATCH  /api/products/<id>          # Actualizar (genera notificación)
DELETE /api/products/<id>          # Eliminar
```

### Inventario
```
GET    /api/inventory              # Listar todos
POST   /api/inventory              # Crear item
POST   /api/inventory/<id>/buy     # Comprar unidad
```

### Webhook
```
POST   /notify                     # Notificaciones de Orion
```

## 🌍 Multi-idioma

La interfaz soporta:
- 🇪🇸 **Español** (default)
- 🇬🇧 **English**

Toggle en navbar. Preferencias guardadas en localStorage.

## 🌙 Modos de Visualización

- **Light Mode** (default)
- **Dark Mode**

Toggle en navbar. Estilos con CSS variables para fácil cambio de tema.

## 📁 Estructura del Proyecto

```
practica2-fiware/
├── app/                         # Backend Flask
│   ├── app.py                   # Aplicación principal
│   ├── config.py                # Configuración
│   ├── models.py                # Modelos NGSI-v2
│   ├── orion_client.py          # Cliente HTTP Orion
│   ├── validators.py            # Validaciones
│   ├── context_providers.py     # Registro proveedores
│   └── socketio_handlers.py     # Handlers WebSocket
├── templates/                   # HTML templates
├── static/                      # CSS, JS, imágenes
│   ├── css/
│   ├── js/
│   └── images/
├── scripts/                     # Scripts de inicialización
├── docker-compose.yml           # Orquestación Docker
├── Dockerfile                   # Imagen Flask
├── requirements.txt             # Dependencias Python
├── PRD.md                       # Requisitos funcionales
├── architecture.md              # Arquitectura técnica
├── data_model.md                # Modelo de datos NGSI-v2
└── AGENTS.md                    # Flujo GitHub Flow

```

## 📊 Modelo de Datos

Entidades NGSIv2:
- **Employee**: Trabajadores (1:1 Store)
- **Store**: Ubicaciones físicas
- **Product**: Catálogo de artículos
- **Shelf**: Estanterías dentro de tienda (1:M Store)
- **InventoryItem**: Vínculo producto-estantería (1:M Product, Shelf)

Ver [data_model.md](data_model.md) para detalles completos.

## 🔔 Suscripciones en Tiempo Real

### Cambios de Precio
Cuando cambia el precio de un producto, Orion notifica:
```
POST /notify
{
  "subscriptionId": "...",
  "data": [{"id": "product:001", "type": "Product", "price": {"value": 99.99}}]
}
```

Servidor → Clientes via Socket.IO: `price_changed`

### Bajo Stock
Cuando stockCount ≤ 10:
```
POST /notify
{
  "subscriptionId": "...",
  "data": [{"id": "inventoryitem:001", "type": "InventoryItem", "stockCount": {...}}]
}
```

Servidor → Clientes via Socket.IO: `low_stock`

## 🛠️ Desarrollo

### Setup Local (sin Docker)

```bash
# Crear entorno virtual
python3.9 -m venv .venv
source .venv/bin/activate

# Instalar dependencias
pip install -r requirements.txt

# Variables de entorno
export FLASK_ENV=development
export FLASK_DEBUG=1
export ORION_URL=http://localhost:1026

# Ejecutar
python app/app.py
```

### Testing de Endpoints

```bash
# Listar empleados
curl -X GET http://localhost:5000/api/employees

# Crear producto
curl -X POST http://localhost:5000/api/products \
  -H "Content-Type: application/json" \
  -d '{"name": "Tornillo M8", "price": 0.45, "size": "M8", "color": "#C0C0C0"}'

# Health check
curl http://localhost:5000/health
```

## 📚 Documentación

- **[PRD.md](PRD.md)**: Requisitos funcionales y user stories
- **[architecture.md](architecture.md)**: Arquitectura técnica y flujos
- **[data_model.md](data_model.md)**: Modelo NGSI-v2, validaciones, índices
- **[AGENTS.md](AGENTS.md)**: Protocolo GitHub Flow

## 🔗 Tecnologías

| Componente | Tecnología |
|-----------|-----------|
| Backend | Flask 2.3, Python 3.9 |
| Real-time | Flask-SocketIO, Socket.IO |
| Frontend | HTML5, CSS3, JS vanilla |
| Mapas | Leaflet.js v1.9.4 |
| 3D | Three.js r128 |
| Broker | FIWARE Orion NGSIv2 |
| BD | MongoDB 5.0+ |
| Contenedores | Docker, Docker Compose |
| Icons | Font Awesome 6 |

## 📝 User Stories Implementadas

- [x] US-001: Gestión de Empleados
- [x] US-002: Gestión de Tiendas
- [x] US-003: Gestión de Productos
- [ ] US-004: Visualización Inventario por Producto
- [ ] US-005: Visualización Detallada de Almacén
- [ ] US-006: Notificaciones en Tiempo Real
- [ ] US-007: Mapa Global de Almacenes
- [ ] US-008: Multi-idioma
- [ ] US-009: Dark/Light Mode
- [ ] US-010: Validación de Formularios
- [ ] US-011: Diagrama UML
- [ ] US-012: Carga de Datos Iniciales

## ⚠️ Variables de Entorno (.env)

```
ORION_VERSION=latest
ORION_PORT=1026
MONGO_USER=admin
MONGO_PASSWORD=secret
MONGO_DB=fiware
FLASK_ENV=development
FLASK_DEBUG=1
FLASK_HOST=0.0.0.0
FLASK_PORT=5000
TUTORIAL_APP_PORT=3000
```

## 🐛 Troubleshooting

### Flask no conecta a Orion
```bash
# Verificar Orion está respondiendo
curl -X GET http://localhost:1026/version
```

### Socket.IO no funciona
- Verificar conexión WebSocket en DevTools (Network → WS)
- Revisar logs Flask: `FLASK_DEBUG=1`

### MongoDB vacío
```bash
# Ejecutar script de carga
python scripts/init_db.py
```

## 📄 Licencia

Práctica 2 - XDEI (Gestión de Datos en Entornos Inteligentes)

## 👤 Autor

Desarrollado por: Pablo García (Student ID: XXXX)  
Tutor: Sistema de Agentes IA

---

**Última actualización**: Marzo 2026  
**Estado**: En Desarrollo 🚧
