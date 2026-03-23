# PRD: Aplicación FIWARE de Gestión Inteligente de Almacenes

## 1. Visión General

Aplicación web mejorada para la **gestión inteligente de almacenes** que integra el ecosistema FIWARE con capacidades de:
- **Suscripciones NGSIv2 en tiempo real** para cambios de precios y bajo stock
- **Notificaciones bidireccionales** (servidor → cliente) mediante WebSockets
- **Visualización 3D inmersiva** de estanterías usando Three.js
- **Mapeo geográfico** de tiendas con Leaflet.js
- **Interfaz multilingüe** (ES/EN) con modo Dark/Light

## 2. Objetivos del Sistema

### Objetivo Primario
Proporcionar una plataforma unificada para gestionar empleados, tiendas, productos e inventarios con notificaciones automáticas en tiempo real desde Orion Context Broker.

### Objetivos Secundarios
- Permitir visualización geoespacial de almacenes (mapas)
- Ofrecer experiencia inmersiva de inventario (3D virtual tour)
- Facilitar notificaciones automáticas sobre eventos críticos
- Soportar múltiples idiomas y preferencias visuales
- Garantizar acceso seguro mediante autenticación (usuarios y contraseñas)

## 3. User Stories

### US-001: Gestión de Empleados
**Como** gerente de almacén  
**Quiero** crear, ver, modificar y eliminar empleados  
**Para** mantener actualizado el registro de personal

**Criterios de Aceptación:**
- Ver tabla con foto, nombre, email, skills
- Crear empleado con email, fecha contratación, skills, usuario/contraseña
- Asignar empleado a UN único almacén
- Modificar datos del empleado
- Eliminar empleado

---

### US-002: Gestión de Tiendas
**Como** administrador  
**Quiero** crear y modificar tiendas con toda su información  
**Para** tener un registro completo de ubicaciones y capacidades

**Criterios de Aceptación:**
- Ver tabla con foto almacén, nombre, país (código), temperatura, humedad
- Crear tienda: nombre, URL, teléfono, código país, capacidad (m³), descripción
- Recibir datos de temperatura/humedad desde proveedor externo (tutorial container)
- Recibir tweets del almacén desde proveedor externo
- Ver información con elementos visuales

---

### US-003: Gestión de Productos
**Como** gestor de inventario  
**Quiero** gestionar el catálogo de productos  
**Para** tener control sobre qué hay disponible

**Criterios de Aceptación:**
- Ver tabla: imagen, nombre, color (hex square), tamaño
- Crear producto con nombre, precio, tamaño, color (RGB hex)
- Modificar precio (genera notificación a todos los clientes viendo el producto)
- Eliminar producto

---

### US-004: Visualización de Inventario por Producto
**Como** analista  
**Quiero** ver dónde están distribuidas las unidades de un producto  
**Para** conocer disponibilidad por almacén y estantería

**Criterios de Aceptación:**
- Tabla agrupada por Store mostrando stockCount total
- Sub-tabla mostrando shelfCount por estantería
- Botón para añadir producto a otra estantería del mismo almacén
- Select dinámico: mostrar solo estanterías que NO contienen el producto

---

### US-005: Visualización Detallada de Almacén
**Como** operario  
**Quiero** ver el detalle completo de un almacén  
**Para** gestionar el inventario en tiempo real

**Criterios de Aceptación:**
- Mapa Leaflet mostrando ubicación del almacén
- Virtual tour 3D (Three.js) con estanterías, productos y cantidades
- Tabla de inventario agrupada por estantería:
  - Nombre estantería, barra de progreso (llenado %), colores según capacidad
  - Productos: imagen, nombre, precio, tamaño, color, stockCount, shelfCount
- Botones para:
  - Comprar unidad (PATCH a Orion: decrementa shelfCount y stockCount)
  - Añadir nueva estantería
  - Modificar estantería
  - Añadir producto a estantería
- Tarjeta visual con temperatura/humedad (iconos + valores numéricos)
- Sección de tweets del almacén
- Apartado de notificaciones en tiempo real

---

### US-006: Notificaciones en Tiempo Real
**Como** usuario  
**Quiero** recibir notificaciones sobre cambios críticos  
**Para** reaccionar rápidamente

**Criterios de Aceptación:**
- Notificación cuando baja stock de producto a nivel crítico (< 10 unidades)
- Notificación cuando cambia el precio de un producto
- Actualización automática en UI mediante Socket.IO
- Indicador visual de notificación pendiente
- Reflejo de cambios de precio en TODAS las vistas donde aparezca el producto

---

### US-007: Mapa Global de Almacenes
**Como** planificador  
**Quiero** ver todas las tiendas en un mapa interactivo  
**Para** tener visión geográfica de la red

**Criterios de Aceptación:**
- Mapa Leaflet con ubicación de todas las tiendas
- Al pasar cursor: mostrar tarjeta (imagen + atributos clave)
- Al hacer clic: navegar a detalle del almacén
- Vista "Stores Map" accesible desde navbar

---

### US-008: Soporte Multi-idioma
**Como** usuario internacional  
**Quiero** usar la aplicación en español o inglés  
**Para** mayor comodidad de uso

**Criterios de Aceptación:**
- Toggle de idioma en navbar
- Todos los textos disponibles en ES/EN
- Persistencia de preferencia idioma en localStorage

---

### US-009: Modo Dark/Light
**Como** usuario  
**Quiero** cambiar entre modo claro y oscuro  
**Para** adaptar a mis condiciones de luz

**Criterios de Aceptación:**
- Toggle en navbar
- Toda la UI adaptada a ambos modos
- Persistencia de preferencia en localStorage

---

### US-010: Validación de Formularios
**Como** usuario  
**Quiero** recibir feedback sobre errores de entrada  
**Para** corregir datos correctamente

**Criterios de Aceptación:**
- Validación HTML5 (required, email, pattern, etc.)
- Validación JavaScript adicional
- Mensajes de error claros
- Múltiples tipos de input (text, email, tel, number, date, select, textarea, etc.)

---

### US-011: Diagrama UML del Modelo de Datos
**Como** arquitecto  
**Quiero** visualizar las relaciones entre entidades  
**Para** comprender la estructura de datos

**Criterios de Aceptación:**
- Diagrama UML (Mermaid) visible en sección Home
- Mostrar entidades, atributos y relaciones
- Renderizado correctamente en navegador

---

### US-012: Carga de Datos Iniciales
**Como** administrador  
**Quiero** cargar datos de prueba al iniciar la aplicación  
**Para** tener un entorno de demostración funcional

**Criterios de Aceptación:**
- Script de inicialización con 4 tiendas, 4 empleados, 10 productos
- 4 estanterías por tienda (16 total)
- Mínimo 4 productos por estantería (≥70 inventory items)
- Ejecutable automáticamente o mediante comando

## 4. Requisitos Funcionales

### RF-001: Operaciones CRUD
- Crear, leer, actualizar, eliminar: Employee, Store, Product, Shelf, InventoryItem
- Validación de datos en servidor
- Persistencia en MongoDB vía Orion
- API REST con endpoints /api/employees, /api/stores, /api/products, /api/shelves, /api/inventory

### RF-002: Suscripciones NGSIv2
- Suscripción a cambios de precio de Product
- Suscripción a bajo stock en InventoryItem (threshold: 10 unidades)
- Endpoint para recibir notificaciones: `/notify`
- Reenvío a cliente vía Socket.IO
- Registro automático de suscripciones en startup

### RF-003: Proveedores de Contexto
- Registrar proveedor para temperatura/humedad de Store (tutorial container)
- Registrar proveedor para tweets de Store
- Actualizar datos periódicamente desde Context Providers

### RF-004: Compra de Producto
- PATCH a `/v2/entities/<inventoryitem_id>/attrs`
- Decrementar shelfCount y stockCount usando `{"$inc": -1}`
- Actualizar UI en tiempo real vía Socket.IO

### RF-005: Geolocalización
- Leaflet maps mostrando tiendas y sua información
- Información clickeable para acceder a detalles

### RF-006: Visualización 3D
- Virtual tour con Three.js
- Mostrar estanterías, productos, cantidades

## 5. Requisitos No-Funcionales

### RNF-001: Rendimiento
- Carga de tablas < 2s para 50 ítems
- Notificaciones Socket.IO < 500ms latencia
- Mapa Leaflet interactivo responsivo

### RNF-002: Seguridad
- Autenticación de empleados (username/password)
- Validación en cliente y servidor
- CORS configurado apropiadamente
- Contraseñas hasheadas (bcrypt mínimo 10 rounds)

### RNF-003: Escalabilidad
- Arquitectura preparada para múltiples tiendas
- Base de datos índexada por Store, Product
- Frontend optimizado (lazy loading si necesario)

### RNF-004: Usabilidad
- Interfaz responsive (mobile, tablet, desktop)
- Navbars sticky
- Íconos intuitivos (Font Awesome)
- Feedback visual claro

## 6. Requisitos de UI/UX

### Principios de Diseño
- **CSS sobre JS**: Priorizar estilos CSS para transiciones y animaciones
- **Generación mínima HTML en JS**: Actualizar atributos existentes, no crear elementos
- **Información compacta**: Usar colores, iconos, visuales para reducir texto
- **Accesibilidad**: Usar semántica HTML correcta

### Componentes Visuales
- **Tablas**: Imagen + nombre + valores específicos + botones acción
- **Transiciones CSS**: Ampliación foto empleado al hover
- **Animaciones CSS**: Rotación 360° foto almacén + ampliación simultánea
- **Barra progreso**: Colores según % llenado estantería (verde >75%, amarillo 50-75%, rojo <50%)
- **Iconos**: Font Awesome para país (bandera), categoría, skills
- **Colores**: Mostrar color hex como cuadrado de ese color

### Multi-idioma (ES/EN)
- Toggle en navbar
- Strings centralizados (JSON en JavaScript)
- Idioma por defecto: Español (ES)

### Modo Dark/Light
- Toggle en navbar
- CSS variables para colores tema
- Persistencia localStorage
- Modo por defecto: Light

### Navbar
- Sticky (permanece visible al scroll)
- Links: Home, Products, Stores, Employees, Stores Map
- Resalta sección activa
- Toggles: Idioma, Dark/Light

## 7. Criterios de Aceptación Globales
✅ Aplicación corre sin errores en Docker Compose  
✅ Notificaciones en tiempo real funcionan (Socket.IO)  
✅ Tablas actualizan sin recargar página  
✅ Multi-idioma y Dark/Light operativos  
✅ Mapas y 3D cargan correctamente  
✅ Validación de formularios correcta  
✅ Código limpio, comentado y versionado en Git  
✅ README.md con instrucciones de instalación  
✅ requirements.txt con dependencias  
✅ .gitignore excluyendo .venv y __pycache__

## 8. Hito de Validación (Acceptance Criteria)

La aplicación será considerada completa cuando:
1. Todos los endpoints CRUD funcionen correctamente
2. Las suscripciones de Orion envíen notificaciones sin errores
3. Socket.IO actualice la UI en < 500ms
4. Ambos idiomas (ES/EN) estén traducidos correctamente
5. Dark/Light mode sea funcional en todas las vistas
6. No haya errores de console en navegador
7. La interfaz sea responsive en mobile/tablet/desktop
