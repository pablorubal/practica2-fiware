# Arquitectura Técnica: Sistema FIWARE de Gestión de Almacenes

## 1. Visión General

Plataforma web que integra el ecosistema **FIWARE NGSIv2** para gestión de almacenes inteligentes, con arquitectura componentizada en:
- **Backend**: Flask + Flask-SocketIO (Python)
- **Frontend**: HTML5 + CSS3 + JavaScript vanilla
- **Broker de Contexto**: Orion NGSI-v2 (Docker)
- **Base de Datos**: MongoDB (Docker)
- **Comunicación Real-time**: WebSocket (Socket.IO)

## 2. Diagrama de Arquitectura

```
┌─────────────────────────────────────────────────────────────────┐
│                         CLIENTE (Browser)                        │
│  ┌─────────────────────────────────────────────────────────────┤
│  │ HTML/CSS/JS + Leaflet.js + Three.js + Socket.IO Client      │
│  │ Soporta: ES/EN, Dark/Light, Responsive                      │
│  └─────────────────────────────────────────────────────────────┘
│                             ▲ HTTP/WebSocket
│                             ▼
├─────────────────────────────────────────────────────────────────┤
│                 SERVIDOR (Flask + Flask-SocketIO)               │
│  ┌──────────────────────────────────────────────────────────────┤
│  │ - Rutas REST (/api/employees, /api/stores, etc.)            │
│  │ - Socket.IO Server (notificaciones push)                    │
│  │ - Endpoint /notify (subscripción de Orion)                  │
│  │ - Registro de Context Providers                             │
│  │ - Validación y lógica de negocio                            │
│  └──────────────────────────────────────────────────────────────┘
│         ▲ HTTP (NGSI-v2 REST API)        ▲ HTTP (WebSocket)
│         ▼                                ▼
├─────────────────────────┬─────────────────────────────────────────┤
│                         │                                         │
│  ┌──────────────────────┘                                        │
│  │ ORION Context Broker (Port 1026)                             │
│  │ - CRUD entities (NGSI-v2)                                    │
│  │ - Subscripciones (notificaciones → host.docker.internal)    │
│  │ └─ host.docker.internal:5000/notify                         │
│  │                                                              │
│  └──► MONGODB (Port 27017)                                      │
│       Persistencia de entidades                                 │
│                                                                 │
│  CONTEXT PROVIDERS EXTERNOS (tutorial container):               │
│  - Temperature/RelativeHumidity (Store)                         │
│  - Tweets (Store)                                               │
└─────────────────────────────────────────────────────────────────┘
```

## 3. Stack Tecnológico

| Componente | Rol | Versión/Referencia |
|-----------|-----|-------------------|
| **Docker Compose** | Orquestación | v3.8 |
| **Orion** | Context Broker NGSI-v2 | quay.io/fiware/orion:latest |
| **MongoDB** | Base de datos NoSQL | quay.io/fiware/mongo:latest |
| **Flask** | Framework web Python | 2.3.x |
| **Flask-SocketIO** | WebSocket servidor | 5.3.x |
| **Leaflet.js** | Mapas interactivos | v1.9.4 (CDN) |
| **Three.js** | Gráficos 3D | r128 (CDN) |
| **Socket.IO Client** | WebSocket cliente | v4.5.x (CDN) |
| **Font Awesome** | Iconografía | v6 (CDN) |
| **Python** | Runtime backend | 3.9+ |

## 4. Componentes Principales

### 4.1 Orion Context Broker
**Rol**: Broker NGSI-v2 central, persistencia y orquestación de notificaciones

**Responsabilidades**:
- Gestionar entidades (Employee, Store, Product, Shelf, InventoryItem)
- Recibir operaciones CRUD vía HTTP REST
- Almacenar en MongoDB
- Ejecutar suscripciones (subscriptions)
- Enviar notificaciones a `/notify` en host.docker.internal:5000

**Configuración clave**:
```
- Puerto: 1026
- Database: mongodb://mongo-db
- Context Providers registrados en startup de Flask
- Notificaciones: POST a host.docker.internal:5000/notify
```

### 4.2 MongoDB
**Rol**: Persistencia de datos

**Almacena**:
- Colecciones de entidades NGSI-v2 (Employee, Store, Product, Shelf, InventoryItem)
- Índices para queries rápidas por Store, Product

**Configuración**:
```
- Puerto: 27017
- Usuario: admin
- Contraseña: (desde .env)
- Acceso desde Orion vía red Docker interna
```

### 4.3 Servidor Flask (Backend)
**Rol**: API REST + WebSocket + Lógica de negocio + Registro de Context Providers

**Estructura de módulos**:
```
app/
├── app.py                    # Aplicación Flask + SocketIO
├── config.py                 # Configuración
├── models.py                 # Clases/funciones para entidades
├── orion_client.py           # Cliente NGSI-v2 REST
├── socketio_handlers.py      # Manejo eventos Socket.IO
├── context_providers.py      # Registro de proveedores externos
└── validators.py             # Validaciones de datos
```

**Rutas clave**:
```
GET/POST   /api/employees              - CRUD empleados
GET/POST   /api/stores                 - CRUD tiendas
GET/POST   /api/products               - CRUD productos
GET/POST   /api/shelves                - CRUD estanterías
GET/POST   /api/inventory              - CRUD inventario
PATCH      /api/inventory/<id>/buy     - Compra (decrementa stock)
POST       /notify                     - Webhook Orion (suscripciones)
WebSocket  /socket.io                  - Conexión real-time
GET        /                           - Servir index.html
```

**Puerto**: 5000 (localhost:5000)

**Inicialización (startup)**:
1. Conectar a Orion
2. Registrar Context Providers (temperatura, humedad, tweets)
3. Registrar Suscripciones (cambio precio, bajo stock)
4. Iniciar Socket.IO server

### 4.4 Cliente Frontend
**Rol**: Interfaz de usuario interactiva, renderizado y comunicación real-time

**Estructura**:
```
templates/
├── base.html              # Layout base con navbar y estilos
├── home.html              # Vista Home + Diagrama UML Mermaid
├── employees.html         # Tabla de empleados
├── employees_form.html    # Formulario crear/editarempleado
├── stores.html            # Tabla de tiendas
├── stores_form.html       # Formulario crear/editar tienda
├── products.html          # Tabla de productos
├── products_form.html     # Formulario crear/editar producto
├── store_detail.html      # Detalle tienda (mapa + 3D + inventario)
├── product_detail.html    # Detalle producto (inventario distribuido)

static/
├── css/
│   ├── style.css          # Estilos globales + dark/light + responsive
│   ├── navbar.css         # Navbar sticky
│   ├── forms.css          # Estilos formularios + validación
│   ├── table.css          # Estilos tablas
│   └── animations.css     # Transiciones y animaciones CSS
├── js/
│   ├── main.js            # Lógica general, utilidades
│   ├── socketio.js        # Conexión Socket.IO, listeners
│   ├── i18n.js            # Diccionarios ES/EN, manages idioma
│   ├── form-validator.js  # Validación de formularios
│   ├── leaflet-init.js    # Inicialización mapas Leaflet
│   ├── three-init.js      # Inicialización 3D con Three.js
│   └── notifications.js   # Manejo de notificaciones visuales
└── images/
    └── (imágenes default)
```

**Características**:
- Multi-idioma (ES/EN) vía localStorage + i18n.js
- Dark/Light mode vía CSS variables + localStorage
- Diseño responsive (mobile-first)
- WebSocket para actualizaciones real-time
- Validación HTML5 + JavaScript
- Sin generación dinámica de HTML (solo update atributos)

## 5. Flujos de Datos

### 5.1 Flujo CRUD (Usuario → Backend → Orion)

```
Usuario (UI)
    │
    ├─── Rellena formulario
    ├─── Validación HTML5 + JS (feedback inmediato)
    │
    ├─── POST /api/employees (JSON)
    │
    ▼
Flask Backend (/api/employees handler)
    │
    ├─── Valida datos (tipo, rango, referencias)
    ├─── Hashea contraseña (bcrypt) si es Employee
    ├─── Construye entidad NGSI-v2
    │
    ├─── POST /v2/entities → Orion
    │         {
    │           "id": "employee:001",
    │           "type": "Employee",
    │           "name": {"type": "Text", "value": "..."},
    │           ...
    │         }
    │
    ▼
Orion
    │
    ├─── Valida entidad según esquema NGSI-v2
    ├─── Inserta/Actualiza en MongoDB
    ├─── Retorna 201 Created o 204 No Content
    │
    ▼
Flask Backend
    │
    ├─── Retorna 201/JSON al cliente
    ├─── Emite evento Socket.IO "entity_created"
    │    con datos de la entidad creada
    │
    ▼
Cliente (Socket.IO listener en main.js)
    │
    ├─── Recibe evento "entity_created"
    ├─── Actualiza tabla en DOM (inserta fila nueva SIN recargar)
    ├─── Muestra notificación visual (toast o alert)
    │
    ▼
Usuario (UI actualizada instantáneamente)
```

### 5.2 Flujo de Notificaciones Orion → Backend → Cliente

```
Evento en Orion (ej: cambio de precio de Product)
    │
    ├─── Orion detecta cambio en attribute "price"
    ├─── Ejecuta suscripción registrada
    │
    ├─── Envía POST a http://host.docker.internal:5000/notify
    │    Headers: Content-Type: application/json
    │    Body:
    │         {
    │           "subscriptionId": "...",
    │           "data": [
    │             {
    │               "id": "product:001",
    │               "type": "Product",
    │               "price": {
    │                 "type": "Float",
    │                 "value": 99.99,
    │                 "metadata": {}
    │               }
    │             }
    │           ]
    │         }
    │
    ▼
Flask Backend (/notify endpoint)
    │
    ├─── Recibe POST
    ├─── Parsea JSON
    ├─── Identifica tipo de notificación (price_changed, low_stock, etc.)
    │
    ├─── Emite eventos Socket.IO:
    │    - socket.emit("price_changed", {
    │        product_id: "product:001",
    │        new_price: 99.99
    │      })
    │    O
    │    - socket.emit("low_stock", {
    │        product_id: "product:001",
    │        store_id: "store:001",
    │        quantity: 5
    │      })
    │
    ▼
Cliente (Socket.IO listeners en socketio.js)
    │
    ├─── Recibe evento "price_changed"
    ├─── Localiza TODAS las filas/elementos que usan product:001
    ├─── Actualiza el precio en DOM usando JavaScript (sin recargar)
    ├─── Aplica efecto visual (parpadeo, Color highlight)
    ├─── Muestra notificación tipo toast: "Precio actualizado"
    │
    ▼
Usuario (Ve cambio de precio instantáneamente en TODAS las vistas)
```

### 5.3 Flujo de Compra (Usuario → Orion con $inc)

```
Usuario hace clic en botón "Comprar unidad" en Store Detail
    │
    ├─── JavaScript captura evento click
    ├─── Se envía: POST /api/inventory/inventoryitem:001/buy
    │
    ▼
Flask Backend (/api/inventory/<id>/buy)
    │
    ├─── Recupera el InventoryItem desde Orion
    ├─── Valida que shelfCount > 0
    ├─── Construye PATCH request con operador $inc
    │
    ├─── PATCH /v2/entities/inventoryitem:001/attrs → Orion
    │    Body:
    │       {
    │         "shelfCount": {
    │           "type": "Integer",
    │           "value": {"$inc": -1}
    │         },
    │         "stockCount": {
    │           "type": "Integer",
    │           "value": {"$inc": -1}
    │         }
    │       }
    │
    ▼
Orion (En MongoDB)
    │
    ├─── Ejecuta el operador $inc (decrementa ambos contadores)
    ├─── Actualiza el documento en MongoDB
    ├─── Si stockCount ≤ 10: Trigger notificación "low_stock"
    ├─── Retorna 204 No Content
    │
    ▼
Flask Backend
    │
    ├─── Retorna 200 OK al cliente
    ├─── Emite Socket.IO "stock_updated" con los nuevos valores
    │
    ▼
Cliente (Socket.IO listeners)
    │
    ├─── Actualiza shelfCount y stockCount en tablas
    ├─── Recalcula nivel de llenado (barra progreso)
    ├─── Muestra efecto visual (animación)
    │
    ▼
Usuario (Ve cambio instantáneamente)
```

### 5.4 Flujo de Suscripciones (Startup de Flask)

```
Aplicación inicia: docker-compose up
    │
    ├─── Contest Flask inicia en puerto 5000
    ├─── context_providers.py::register_context_providers()
    │    1. POST /v2/registrations → Orion
    │       Registra proveedor de temperatura/humedad
    │    2. POST /v2/registrations → Orion
    │       Registra proveedor de tweets
    │
    ├─── Flask::register_subscriptions()
    │    1. POST /v2/subscriptions → Orion
    │       {
    │         "description": "Notificar cambios de precio",
    │         "subject": {
    │           "entities": [{"type": "Product"}]
    │         },
    │         "notification": {
    │           "http": {
    │             "url": "http://host.docker.internal:5000/notify"
    │           }
    │         },
    │         "attrs": ["price"]
    │       }
    │
    │    2. POST /v2/subscriptions → Orion
    │       {
    │         "description": "Notificar bajo stock",
    │         "subject": {
    │           "entities": [{"type": "InventoryItem"}],
    │           "condition": {
    │             "attrs": ["stockCount"],
    │             "expression": {"q": "stockCount<10"}
    │           }
    │         },
    │         "notification": {
    │           "http": {
    │             "url": "http://host.docker.internal:5000/notify"
    │           }
    │         }
    │       }
    │
    ▼
Orion
    │
    ├─── Registra suscripciones en su base de datos
    ├─── A partir de ahora, cada cambio en Price o bajo stockCount
    │    genera una notificación HTTP POST a /notify
    │
    ▼
(Luego, cualquier cambio gatilla el Flujo 5.2 de Notificaciones)
```

## 6. Integraciones de Terceros

### 6.1 Leaflet.js (Mapas)
- **Uso**: Vista "Stores Map" + Detalle de Store
- **Integración**: CDN en templates/base.html `<head>`
- **Inicialización**: `static/js/leaflet-init.js`
  - Carga tiendas vía AJAX `/api/stores`
  - Crea markers en mapa
  - Al hover: muestra popup con foto y datos clave
  - Al click: navega a `/store_detail/<store_id>`

### 6.2 Three.js (3D)
- **Uso**: Virtual tour de estanterías en Store Detail
- **Integración**: CDN en templates/store_detail.html `<head>`
- **Inicialización**: `static/js/three-init.js`
  - Construye escena 3D con geometría simplicada
  - Carga estructura de estanterías vía AJAX `/api/stores/<id>/shelves`
  - Carga ítems de inventario y los posiciona
  - Permite rotación/zoom interactivo

### 6.3 Socket.IO (WebSocket)
- **Cliente**: CDN en templates/base.html `<head>`
- **Servidor**: Flask-SocketIO (integrado en app.py)
- **Eventos principales**:
  - `entity_created`, `entity_updated`, `entity_deleted`
  - `price_changed`, `low_stock`
  - `authentication` (opcional si implementamos login)
- **Reintento automático**: Socket.IO maneja reconexión automática

### 6.4 Font Awesome (Iconografía)
- **Uso**: Íconos en navegación, tablas, estados
- **Integración**: CDN en templates/base.html `<head>`
- Ejemplos: banderas (país), skills, categorías, acciones

## 7. Configuración Docker Compose

**Archivo**: docker-compose.yml

**Servicios**:
```yaml
services:
  orion-v2:
    image: quay.io/fiware/orion:latest
    ports:
      - "${ORION_PORT}:${ORION_PORT}"  # 1026
    depends_on:
      - mongo-db
    command: -dbURI mongodb://mongo-db -logLevel DEBUG

  mongo-db:
    image: quay.io/fiware/mongo:latest
    ports:
      - "27017:27017"
    environment:
      MONGO_INITDB_ROOT_USERNAME: admin
      MONGO_INITDB_ROOT_PASSWORD: secret

  tutorial:  # Context Providers externos (temperatura, tweets)
    image: quay.io/fiware/tutorials.context-provider:latest
    ports:
      - "3000:3000"
    depends_on:
      - orion-v2

  app:  # Servidor Flask
    build: .
    ports:
      - "5000:5000"
    depends_on:
      - orion-v2
    volumes:
      - .:/app  # Desarrollo: hot-reload
    environment:
      FLASK_ENV: development
      ORION_URL: http://orion:1026
      MONGO_URL: mongodb://admin:secret@mongo-db:27017

networks:
  default:
    driver: bridge
```

**Redes**:
- `default`: Conecta todos los servicios internamente
- Desde Flask: acceso a `orion:1026`, `mongo-db:27017`, `tutorial:3000`
- Desde Orion (para callbacks): acceso a `host.docker.internal:5000`

## 8. Seguridad

### Autenticación
- Empleados con username/password hasheados (bcrypt, 10+ rounds)
- Validación en formulario (HTML5) + servidor (Flask)
- Session storage (cookies con HttpOnly flag)
- Opcional: JWT tokens

### Validación
- HTML5 constraints (required, pattern, email, number, etc.)
- Validación JavaScript (tipos, rangos, referencias)
- Validación servidor (Flask validators)
- Sanitización: escapar inputs evitar XSS

### CORS
- Flask configurado para aceptar requests del cliente
- Orion accesible desde Flask (red Docker)
- Orion notifica a Flask vía host.docker.internal

### Contraseñas
- Almacenadas hasheadas (nunca en plaintext)
- Nunca se transmiten en respuestas HTTP
- Validadas server-side

## 9. Deployment

### Desarrollo
```bash
docker-compose up -d
# Flask: localhost:5000
# Orion: localhost:1026
# Cliente: navegador en localhost:5000
```

### Producción
- Imagen Docker separada para Flask (Gunicorn + Nginx)
- HTTPS/SSL obligatorio
- Secrets en variables de entorno (no en .env)
- Bases de datos externas (no en Docker)
- Monitoreo y logs centralizados

## 10. Configuración (.env)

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
TUTORIAL_URL=http://tutorial:3000
```

## 11. Performance y Optimización

### Índices MongoDB
```javascript
// En colecciones NGSI-v2:
db.entities.createIndex({ "type": 1 })
db.entities.createIndex({ "storeId": 1 })  // Para empleados y estanterías
db.entities.createIndex({ "stockCount": 1 })  // Para búsquedas de bajo stock
```

### Caché Frontend
- localStorage para preferencias (idioma, dark/light)
- IndexedDB para datos locales si es necesario (tablas grandes)
- HTTP caching headers en respuestas

### Lazy Loading
- Images: usar atributo `loading="lazy"`
- Tablas: paginación o infinite scroll si >100 items

## 12. Testing
- Unit tests: validadores, lógica backend
- Integration tests: endpoints CRUD
- E2E tests: flujos completos (opcional)
- Postman collection para APIs

## 13. Monitoreo
- Logs Flask: nivel DEBUG en desarrollo, INFO en producción
- Logs Orion: integrados
- Alertas: stock bajo, errores API
