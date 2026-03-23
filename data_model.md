# Modelo de Datos: Entidades NGSIv2

## 1. Visión General

Modelo de datos para gestión integral de almacenes inteligentes, basado en **FIWARE NGSI-v2** estándar. Cinco entidades principales con relaciones jerárquicas y valores de contexto externo.

**Principios**:
- Cada instancia es una **entidad NGSI-v2** con `id`, `type`, y atributos con tipos definidos
- Los tipos de datos son `Text`, `Float`, `Integer`, `DateTime`, `Boolean` o custom `StructuredValue`
- Las relaciones se definen mediante referencias (atributo de tipo `Text` con ID de la otra entidad)
- MongoDB persiste todas las entidades bajo Orion mediante NGSI-v2
- Validaciones se aplican tanto en cliente como en servidor

## 2. Entidades

### 2.1 Employee (Empleado)

**Propósito**: Representar trabajadores del almacén

**Atributos**:

| Atributo | Tipo NGSI-v2 | Dominio | Requerido | Descripción |
|----------|------------|--------|----------|------------|
| `id` | (PK) | `employee:XXXX` | ✅ | Identificador único |
| `type` | Constante | `Employee` | ✅ | Tipo entidad |
| `name` | Text | Texto libre | ✅ | Nombre completo |
| `email` | Text | Email válido | ✅ | Correo electrónico |
| `username` | Text | Alfanumérico | ✅ | Usuario para login (único) |
| `password` | Text | Hash bcrypt | ✅ | Contraseña encriptada |
| `dateOfContract` | DateTime | ISO 8601 | ✅ | Fecha contratación |
| `skills` | StructuredValue | ["MachineryDriving", "WritingReports", "CustomerRelationships"] | ✅ | Habilidades |
| `storeId` | Text | `store:XXXX` | ✅ | ID Store asignada |
| `image` | Text | URL o path | ❌ | Foto del empleado |

**Restricciones**:
- `email`: Validar formato email (regex + server-side)
- `username`: Único en sistema (único en MongoDB)
- `password`: Hasheado con bcrypt (mínimo 10 rounds), nunca en plaintext
- `skills`: Array de 0-3 valores de la lista enumerada solamente
- **Un empleado pertenece a EXACTAMENTE 1 Store** (cardinalidad 1:1)
- Relación referencial: `storeId` debe existir como Store válida

**Métodos de Generación de ID**:
```
ID: employee:${timestamp}-${randomUUID}
Ej: employee:1695725400000-a1b2c3d4
```

**Ejemplo NGSI-v2 (JSON)**:
```json
{
  "id": "employee:001",
  "type": "Employee",
  "name": {
    "type": "Text",
    "value": "Juan García López"
  },
  "email": {
    "type": "Text",
    "value": "juan.garcia@empresa.com"
  },
  "username": {
    "type": "Text",
    "value": "jgarcia"
  },
  "password": {
    "type": "Text",
    "value": "$2b$10$examplehashedpassword..."
  },
  "dateOfContract": {
    "type": "DateTime",
    "value": "2024-01-15T09:00:00Z"
  },
  "skills": {
    "type": "StructuredValue",
    "value": ["MachineryDriving", "WritingReports"]
  },
  "storeId": {
    "type": "Text",
    "value": "store:001"
  },
  "image": {
    "type": "Text",
    "value": "/images/employees/juan.jpg"
  }
}
```

---

### 2.2 Store (Tienda/Almacén)

**Propósito**: Representar ubicaciones físicas de almacenes

**Atributos**:

| Atributo | Tipo NGSI-v2 | Dominio | Requerido | Descripción |
|----------|------------|--------|----------|------------|
| `id` | (PK) | `store:XXXX` | ✅ | Identificador único |
| `type` | Constante | `Store` | ✅ | Tipo entidad |
| `name` | Text | Texto libre (único) | ✅ | Nombre tienda |
| `url` | Text | URL válida | ✅ | Sitio web |
| `telephone` | Text | Teléfono internacional | ✅ | Número contacto |
| `countryCode` | Text | ISO 3166-1 alpha-2 | ✅ | Código país (2 chars) |
| `capacity` | Float | m³ (positivo) | ✅ | Capacidad total |
| `description` | Text | Texto amplio | ✅ | Descripción |
| `latitude` | Float | -90 a 90 | ✅ | Coordenada geográfica |
| `longitude` | Float | -180 a 180 | ✅ | Coordenada geográfica |
| `temperature` | Float | °C | ❌ | Temperatura (Context Provider) |
| `relativeHumidity` | Float | % (0-100) | ❌ | Humedad relativa (Context Provider) |
| `tweets` | StructuredValue | Array de strings | ❌ | Tweets asociados (Context Provider) |
| `image` | Text | URL o path | ❌ | Foto almacén |

**Restricciones**:
- `name`: Único en sistema
- `countryCode`: Exactamente 2 caracteres mayúsculas, ISO 3166-1 válido
- `capacity`: > 0
- `latitude`, `longitude`: Validar rango WGS84
- `temperature`, `relativeHumidity`, `tweets`: **Read-only**, proporcionados por Context Provider (tutorial container)
- No se pueden modificar directamente; Orion los obtiene del proveedor externo

**Métodos de Generación de ID**:
```
ID: store:${número secuencial} o store:${código_país}-${número}
Ej: store:001 o store:ES-MAD-001
```

**Ejemplo NGSI-v2**:
```json
{
  "id": "store:001",
  "type": "Store",
  "name": {
    "type": "Text",
    "value": "Almacén Central Madrid"
  },
  "url": {
    "type": "Text",
    "value": "https://almacenes.ejemplo.com/madrid"
  },
  "telephone": {
    "type": "Text",
    "value": "+34 91 555 1234"
  },
  "countryCode": {
    "type": "Text",
    "value": "ES"
  },
  "capacity": {
    "type": "Float",
    "value": 5000.0
  },
  "description": {
    "type": "Text",
    "value": "Centro logístico principal para distribución en zona centro de España. Equipado con sistemas de climatización. Horario 24/7."
  },
  "latitude": {
    "type": "Float",
    "value": 40.4168
  },
  "longitude": {
    "type": "Float",
    "value": -3.7038
  },
  "temperature": {
    "type": "Float",
    "value": 22.5
  },
  "relativeHumidity": {
    "type": "Float",
    "value": 55.0
  },
  "tweets": {
    "type": "StructuredValue",
    "value": [
      "Nueva llegada de stock en Madrid",
      "Jornadas de observación técnicas en el almacén"
    ]
  },
  "image": {
    "type": "Text",
    "value": "/images/stores/madrid.jpg"
  }
}
```

---

### 2.3 Product (Producto)

**Propósito**: Representar items disponibles en inventario

**Atributos**:

| Atributo | Tipo NGSI-v2 | Dominio | Requerido | Descripción |
|----------|------------|--------|----------|------------|
| `id` | (PK) | `product:XXXX` | ✅ | Identificador único |
| `type` | Constante | `Product` | ✅ | Tipo entidad |
| `name` | Text | Texto libre (único) | ✅ | Nombre producto |
| `price` | Float | EUR (positivo) | ✅ | Precio actual |
| `size` | Text | S/M/L/XL o libre | ✅ | Tamaño |
| `color` | Text | Hex RGB (#RRGGBB) | ✅ | Color en hexadecimal |
| `image` | Text | URL o path | ❌ | Foto del producto |

**Restricciones**:
- `name`: Único en sistema
- `price`: > 0
- `color`: Validar formato hexadecimal exacto: `^#[0-9A-Fa-f]{6}$`
- **Ver nota importante abajo**: El cambio de `price` genera notificación a suscriptores

**Métodos de Generación de ID**:
```
ID: product:${nombre-simplificado} o product:${número}
Ej: product:tornillo-m8 o product:001
```

**Notas Importantes**:
1. Cuando un usuario modifica el atributo `price`, Orion ejecuta la suscripción registrada
2. Envía notificación POST a `/notify` del servidor Flask
3. Flask re-emite a todos los clientes conectados: `socket.emit("price_changed", ...)`
4. Todos los elementos de UI que muestren este producto se actualizan sin recargar

**Ejemplo NGSI-v2**:
```json
{
  "id": "product:001",
  "type": "Product",
  "name": {
    "type": "Text",
    "value": "Tornillo M8x50 Acero Inoxidable"
  },
  "price": {
    "type": "Float",
    "value": 0.45
  },
  "size": {
    "type": "Text",
    "value": "M8x50"
  },
  "color": {
    "type": "Text",
    "value": "#C0C0C0"
  },
  "image": {
    "type": "Text",
    "value": "/images/products/tornillo-m8.jpg"
  }
}
```

---

### 2.4 Shelf (Estantería)

**Propósito**: Representar estanterías dentro de tiendas

**Atributos**:

| Atributo | Tipo NGSI-v2 | Dominio | Requerido | Descripción |
|----------|------------|--------|----------|------------|
| `id` | (PK) | `shelf:XXXX` | ✅ | Identificador único |
| `type` | Constante | `Shelf` | ✅ | Tipo entidad |
| `name` | Text | Texto libre | ✅ | Nombre estantería |
| `storeId` | Text | `store:XXXX` | ✅ | ID Store contenedora |
| `capacity` | Float | Unidades | ✅ | Capacidad máxima |
| `level` | Integer | 1-N | ✅ | Nivel de posicionamiento |

**Restricciones**:
- Una Shelf pertenece a EXACTAMENTE 1 Store
- `capacity`: > 0
- `level`: Número entero positivo único dentro de su Store
- Relación referencial: `storeId` debe existir
- Tupla única: (storeId, level) no puede repetirse

**Métodos de Generación de ID**:
```
ID: shelf:${storeId}-${nivel} o shelf:${número-secuencial}
Ej: shelf:st001-01 o shelf:001
```

**Cardinalidad**:
- 1 Store contiene M Shelves (1:M)
- 1 Shelf pertenece a 1 Store (M:1 inversa)

**Ejemplo NGSI-v2**:
```json
{
  "id": "shelf:001",
  "type": "Shelf",
  "name": {
    "type": "Text",
    "value": "Estantería A1 - Nivel 1"
  },
  "storeId": {
    "type": "Text",
    "value": "store:001"
  },
  "capacity": {
    "type": "Float",
    "value": 500.0
  },
  "level": {
    "type": "Integer",
    "value": 1
  }
}
```

---

### 2.5 InventoryItem (Ítem de Inventario)

**Propósito**: Vincular productos a estanterías + tiendas, con conteos de stock

**Atributos**:

| Atributo | Tipo NGSI-v2 | Dominio | Requerido | Descripción |
|----------|------------|--------|----------|------------|
| `id` | (PK) | `inventoryitem:XXXX` | ✅ | Identificador único |
| `type` | Constante | `InventoryItem` | ✅ | Tipo entidad |
| `productId` | Text | `product:XXXX` | ✅ | ID del producto |
| `shelfId` | Text | `shelf:XXXX` | ✅ | ID de la estantería |
| `storeId` | Text | `store:XXXX` | ✅ | ID Store (redundante pero útil) |
| `shelfCount` | Integer | Unidades ≥ 0 | ✅ | Cantidad en esta estantería |
| `stockCount` | Integer | Unidades ≥ 0 | ✅ | Cantidad total en tienda |

**Restricciones**:
- Tupla ÚNICA: (productId, shelfId, storeId) no puede duplicarse
- `shelfCount`: 0 ≤ valor ≤ capacity del Shelf
- `stockCount`: = SUM(shelfCount) para mismo Product en mismo Store
- Relaciones referenciales: productId, shelfId, storeId deben existir
- **Notificación automática**: Si `stockCount` ≤ 10 → genera notificación "low_stock"

**Métodos de Generación de ID**:
```
ID: inventoryitem:${productId}-${shelfId} o inventoryitem:${número}
Ej: inventoryitem:prod001-shelf001 o inventoryitem:00001
```

**Notas Importantes**:
1. Cuando `stockCount` desciende a ≤ 10, Orion ejecuta suscripción de bajo stock
2. Envía notificación POST a `/notify`
3. Solo se modifica mediante:
   - Creación de nuevo InventoryItem
   - PATCH con operador $inc (compra de unidad)
   - Eliminación del item

**Ejemplo NGSI-v2**:
```json
{
  "id": "inventoryitem:001",
  "type": "InventoryItem",
  "productId": {
    "type": "Text",
    "value": "product:001"
  },
  "shelfId": {
    "type": "Text",
    "value": "shelf:001"
  },
  "storeId": {
    "type": "Text",
    "value": "store:001"
  },
  "shelfCount": {
    "type": "Integer",
    "value": 150
  },
  "stockCount": {
    "type": "Integer",
    "value": 450
  }
}
```

**Operación de Compra (PATCH con $inc)**:
```
PATCH /v2/entities/inventoryitem:001/attrs
Content-Type: application/json

{
  "shelfCount": {
    "type": "Integer",
    "value": {"$inc": -1}
  },
  "stockCount": {
    "type": "Integer",
    "value": {"$inc": -1}
  }
}

Respuesta: 204 No Content
```

---

## 3. Relaciones y Cardinalidades

### Diagrama Conceptual
```
Employee (M) ──works_in──► (1) Store
   (un empleado trabaja en UN único Store)

Store (1) ◄──contains─── (M) Shelf
   (un Store contiene múltiples Shelves)

Product (1) ◄──appears_in─── (M) InventoryItem
   (un Product aparece en múltiples InventoryItems)

Shelf (1) ◄──holds─── (M) InventoryItem
   (una Shelf contiene múltiples InventoryItems)

Store (1) ◄─-(via InventoryItem)─── (M) Product
   (indirecta: un Store tiene múltiples Products en inventario)
```

### Matriz de Cardinalidades

| Entidad A | Relación | Entidad B | Card. | Restricción |
|-----------|----------|-----------|-------|------------|
| Employee | Trabaja en | Store | M:1 | Un empleado EXACTAMENTE en 1 Store |
| Store | Contiene | Shelf | 1:M | Una tienda contiene 0..* estanterías |
| Product | Aparece en | InventoryItem | 1:M | Un producto en 0..* items de inventario |
| Shelf | Almacena | InventoryItem | 1:M | Una estantería contiene 0..* items |

---

## 4. Validaciones y Restricciones

### Validaciones por Tipo de Dato

#### Email (Employee.email)
```
Patrón: ^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$
Implementación:
  - HTML5: <input type="email" required>
  - JavaScript: validador personalizado
  - Servidor: regex o librería de validación
```

#### Color (Product.color)
```
Formato: #RRGGBB (hexadecimal, 6 dígitos)
Patrón: ^#[0-9A-Fa-f]{6}$
Válido: #FF5733, #00FF00, #0000FF
Inválido: #FFF, FF5733, #GGGGGG
```

#### CountryCode (Store.countryCode)
```
Formato: Exactamente 2 caracteres mayúsculas
Patrón: ^[A-Z]{2}$
Valores válidos: ISO 3166-1 alpha-2 (ES, FR, DE, GB, etc.)
Validación: Contra lista ISO
```

#### Coordenadas Geográficas (Store)
```
Latitude:
  - Rango: -90.0 ≤ valor ≤ 90.0
  - Tipo: Float
  
Longitude:
  - Rango: -180.0 ≤ valor ≤ 180.0
  - Tipo: Float

Sistema: WGS84 (estándar)
```

#### Números Positivos
```
Store.capacity > 0
Store.relativeHumidity: 0 ≤ valor ≤ 100 (%)
Store.temperature: -50 ≤ valor ≤ 50 (°C típico)
Product.price > 0
Shelf.capacity > 0
InventoryItem.shelfCount ≥ 0
InventoryItem.stockCount ≥ 0
```

#### Skills (Employee.skills)
```
Tipo: Array de valores enumerados
Valores permitidos (SOLO estos 3):
  - "MachineryDriving"
  - "WritingReports"
  - "CustomerRelationships"

Array vacío: Permitido
Máximo 3 valores: 0..3
No se permiten valores duplicados

Ejemplo válido: ["MachineryDriving", "WritingReports"]
Ejemplo inválido: ["MachineryDriving", "OtherSkill"]
```

### Restricciones de Negocio

#### 1. Unicidad
```
Product.name: Único en el sistema
  - Índice MongoDB: db.entities.createIndex({"name": 1}, {unique: true, partialFilterExpression: {"type": "Product"}})

Employee.username: Único en el sistema
  - Índice: db.entities.createIndex({"username": 1}, {unique: true, partialFilterExpression: {"type": "Employee"}})

Employee.email: Único en el sistema
  - Índice: db.entities.createIndex({"email": 1}, {unique: true, partialFilterExpression: {"type": "Employee"}})

Tupla (Product, Shelf) en InventoryItem: Única
  - Un producto NO puede aparecer dos veces en la misma estantería
```

#### 2. Integridad Referencial
```
Employee.storeId:
  - Debe referir a un Store existente
  - Validar en INSERT/UPDATE

Shelf.storeId:
  - Debe referir a un Store existente
  - Validar en INSERT/UPDATE

InventoryItem.productId:
  - Debe referir a un Product existente
  - Validar en INSERT/UPDATE

InventoryItem.shelfId:
  - Debe referir a un Shelf existente
  - Validar en INSERT/UPDATE

InventoryItem.storeId:
  - Debe referir a un Store existente
  - Validar en INSERT/UPDATE
  - Además, debe coincidir con Shelf.storeId
```

#### 3. Consistencia de Capacidad
```
InventoryItem.shelfCount ≤ Shelf.capacity
  - Al crear InventoryItem: validar que shelfCount ≤ capacity
  - Al incrementar shelfCount: validar no exceder capacity

Ejemplo:
  - Shelf.capacity = 500
  - InventoryItem.shelfCount = 600  → ERROR
```

#### 4. Consistencia de Stock
```
InventoryItem.stockCount = SUM(shelfCount) para (Product, Store)
  
Ejemplo Store:001, Product:001:
  - InventoryItem:001 (Shelf:001): shelfCount=100
  - InventoryItem:002 (Shelf:002): shelfCount=200
  - InventoryItem:003 (Shelf:003): shelfCount=150
  - → stockCount debe ser 450 en TODOS los items del mismo producto en la misma tienda

Nota: En Orion, cada InventoryItem tiene su propio stockCount,
pero TODOS los items del mismo (Product, Store) deben tener el mismo valor.
```

#### 5. Cardinalidad Employee ↔ Store
```
Un Employee trabaja en EXACTAMENTE 1 Store:
  - employee.storeId es obligatorio (not null)
  - employee.storeId es singular (no array)
  - Un empleado NO puede pertenecer a múltiples tiendas

Verificación:
  - En CREATE: validateir que storeId es único y válido
  - En UPDATE: permitir cambio de Store (empleado traslado)
  - En DELETE Store: borrar o reasignar empleados
```

---

## 5. Diagrama UML (Mermaid)

```mermaid
erDiagram
    EMPLOYEE ||--o{ STORE : "works_in (M:1)"
    STORE ||--o{ SHELF : "contains (1:M)"
    STORE ||--o{ INVENTORYITEM : "has_items (1:M)"
    PRODUCT ||--o{ INVENTORYITEM : "appears_in (1:M)"
    SHELF ||--o{ INVENTORYITEM : "holds (1:M)"

    EMPLOYEE {
        string id PK "employee:XXXX"
        string type "Employee"
        string name
        string email UK
        string username UK
        string password
        string dateOfContract
        array skills "0-3 values"
        string storeId FK
        string image
    }

    STORE {
        string id PK "store:XXXX"
        string type "Store"
        string name UK
        string url
        string telephone
        string countryCode "ISO 2-char"
        float capacity "m³"
        string description
        float latitude "-90 to 90"
        float longitude "-180 to 180"
        float temperature "Context Provider"
        float relativeHumidity "Context Provider (%)"
        array tweets "Context Provider"
        string image
    }

    PRODUCT {
        string id PK "product:XXXX"
        string type "Product"
        string name UK
        float price "EUR"
        string size "S/M/L/XL"
        string color "Hex RGB"
        string image
    }

    SHELF {
        string id PK "shelf:XXXX"
        string type "Shelf"
        string name
        string storeId FK
        float capacity "units"
        integer level "1-N"
    }

    INVENTORYITEM {
        string id PK "inventoryitem:XXXX"
        string type "InventoryItem"
        string productId FK
        string shelfId FK
        string storeId FK
        integer shelfCount "units"
        integer stockCount "units"
    }
```

---

## 6. Ejemplos de Instancias (Datos Iniciales)

### Tiendas (4 total)
```json
[
  {
    "id": "store:001",
    "type": "Store",
    "name": {"type": "Text", "value": "Almacén Madrid"},
    "countryCode": {"type": "Text", "value": "ES"},
    "latitude": {"type": "Float", "value": 40.4168},
    "longitude": {"type": "Float", "value": -3.7038}
  },
  {
    "id": "store:002",
    "type": "Store",
    "name": {"type": "Text", "value": "Centro Barcelona"},
    "countryCode": {"type": "Text", "value": "ES"},
    "latitude": {"type": "Float", "value": 41.3851},
    "longitude": {"type": "Float", "value": 2.1734}
  },
  {
    "id": "store:003",
    "type": "Store",
    "name": {"type": "Text", "value": "Almacén París"},
    "countryCode": {"type": "Text", "value": "FR"},
    "latitude": {"type": "Float", "value": 48.8566},
    "longitude": {"type": "Float", "value": 2.3522}
  },
  {
    "id": "store:004",
    "type": "Store",
    "name": {"type": "Text", "value": "Centro Berlín"},
    "countryCode": {"type": "Text", "value": "DE"},
    "latitude": {"type": "Float", "value": 52.5200},
    "longitude": {"type": "Float", "value": 13.4050}
  }
]
```

### Empleados (4 total, 1 por Store)
```json
[
  {"id": "employee:001", "name": {"type": "Text", "value": "Juan García"}, "storeId": {"type": "Text", "value": "store:001"}},
  {"id": "employee:002", "name": {"type": "Text", "value": "María López"}, "storeId": {"type": "Text", "value": "store:002"}},
  {"id": "employee:003", "name": {"type": "Text", "value": "Pierre Martin"}, "storeId": {"type": "Text", "value": "store:003"}},
  {"id": "employee:004", "name": {"type": "Text", "value": "Klaus Mueller"}, "storeId": {"type": "Text", "value": "store:004"}}
]
```

### Productos (10 total)
```json
[
  {"id": "product:001", "name": {"type": "Text", "value": "Tornillo M8"}, "color": {"type": "Text", "value": "#C0C0C0"}},
  {"id": "product:002", "name": {"type": "Text", "value": "Tuerca M8"}, "color": {"type": "Text", "value": "#FFD700"}},
  {"id": "product:003", "name": {"type": "Text", "value": "Arandela M8"}, "color": {"type": "Text", "value": "#FF0000"}},
  {"id": "product:004", "name": {"type": "Text", "value": "Remache"}, "color": {"type": "Text", "value": "#00FF00"}},
  {"id": "product:005", "name": {"type": "Text", "value": "Perno"}, "color": {"type": "Text", "value": "#0000FF"}},
  {"id": "product:006", "name": {"type": "Text", "value": "Pasador"}, "color": {"type": "Text", "value": "#FFFF00"}},
  {"id": "product:007", "name": {"type": "Text", "value": "Cadena"}, "color": {"type": "Text", "value": "#FF00FF"}},
  {"id": "product:008", "name": {"type": "Text", "value": "Correa"}, "color": {"type": "Text", "value": "#00FFFF"}},
  {"id": "product:009", "name": {"type": "Text", "value": "Engranaje"}, "color": {"type": "Text", "value": "#FFA500"}},
  {"id": "product:010", "name": {"type": "Text", "value": "Rodamiento"}, "color": {"type": "Text", "value": "#800080"}}
]
```

### Estanterías (16 total = 4 Stores × 4 Shelves/Store)
```
store:001: shelf:001, shelf:002, shelf:003, shelf:004
store:002: shelf:005, shelf:006, shelf:007, shelf:008
store:003: shelf:009, shelf:010, shelf:011, shelf:012
store:004: shelf:013, shelf:014, shelf:015, shelf:016
```

### InventoryItems (70-80 items = ~4-5 productos por estantería)
```
Mínimo requisito: 4 productos por estantería
16 estanterías × 4 productos = 64 items (+ extras para mayor realismo)

Distribución sugerida:
- Shelf 001: product:001, 002, 003, 004, 005 (5 productos)
- Shelf 002: product:002, 003, 006, 007 (4 productos)
- Shelf 003: product:004, 008, 009 (3 - no cumple, agregar 1 más)
- ... (repetir patrón para todas las 16 estanterías)
```

---

## 7. Historial y Cambios de Datos

### Flujo de Creación
```
1. Usuario en UI crea entidad (ej: Product)
2. Validación HTML5 + JS
3. POST /api/products → Flask
4. Flask valida (tipos, referencias, unicidad)
5. Flask construye NGSI-v2 entity
6. POST /v2/entities → Orion
7. Orion valida y persiste en MongoDB
8. Orion retorna 201
9. Flask emite Socket.IO "entity_created"
10. Cliente actualiza tabla sin recargar
```

### Flujo de Actualización
```
1. Usuario modifica entidad (ej: cambio precio de Product)
2. PATCH /api/products/product:001
3. Flask valida cambio
4. PATCH /v2/entities/product:001/attrs → Orion
5. Orion actualiza en MongoDB
6. Orion ejecuta subscripción (si está registrada)
7. Orion POST a /notify → Flask
8. Flask emite Socket.IO "price_changed"
9. Cliente actualiza TODAS las vistas donde aparece el producto
```

### Flujo de Eliminación
```
1. Usuario hace clic en eliminar
2. DELETE /api/products/product:001
3. Flask valida que no hay referencias (InventoryItems)
4. DELETE /v2/entities/product:001 → Orion
5. Orion elimina de MongoDB
6. Orion retorna 204
7. Flask emite Socket.IO "entity_deleted"
8. Cliente elimina fila de tabla
```

---

## 8. Context Providers Externos

### Temperature & RelativeHumidity

**Fuente**: tutorial container (puerto 3000)

**Registro en Orion (Startup Flask)**:
```bash
POST /v2/registrations
Host: localhost:1026

{
  "description": "Weather Context Provider",
  "dataProvided": {
    "entities": [{"type": "Store"}],
    "attrs": ["temperature", "relativeHumidity"]
  },
  "provider": {
    "http": {
      "url": "http://tutorial:3000/random"
    }
  },
  "expires": "2099-12-31T23:59:59Z"
}
```

**Actualización**: Tutorial genera valores aleatorios cuando se consultan

### Tweets

**Fuente**: tutorial container

**Registro en Orion**:
```bash
POST /v2/registrations
Host: localhost:1026

{
  "description": "Tweets Context Provider",
  "dataProvided": {
    "entities": [{"type": "Store"}],
    "attrs": ["tweets"]
  },
  "provider": {
    "http": {
      "url": "http://tutorial:3000/tweets"
    }
  },
  "expires": "2099-12-31T23:59:59Z"
}
```

**Actualización**: Tutorial proporciona array de strings representando tweets

---

## 9. Índices MongoDB Recomendados

```javascript
// En base de datos FIWARE (MongoDB):

// Búsqueda por tipo de entidad
db.entities.createIndex({ "type": 1 });

// Búsqueda de empleados por tienda
db.entities.createIndex(
  { "storeId": 1 },
  { partialFilterExpression: { "type": "Employee" } }
);

// Búsqueda de estanterías por tienda
db.entities.createIndex(
  { "storeId": 1 },
  { partialFilterExpression: { "type": "Shelf" } }
);

// Búsqueda de items de inventario por stock bajo
db.entities.createIndex(
  { "stockCount": 1 },
  { partialFilterExpression: { "type": "InventoryItem" } }
);

// Búsqueda de items por producto
db.entities.createIndex(
  { "productId": 1 },
  { partialFilterExpression: { "type": "InventoryItem" } }
);

// Búsqueda por nombre (para productos)
db.entities.createIndex(
  { "name": 1 },
  { partialFilterExpression: { "type": "Product" }, unique: true }
);

// Búsqueda por username (empleados)
db.entities.createIndex(
  { "username": 1 },
  { partialFilterExpression: { "type": "Employee" }, unique: true }
);
```

---

## 10. Esquema de Validación (JSON Schema opcional)

```json
{
  "Employee": {
    "type": "object",
    "required": ["name", "email", "username", "password", "dateOfContract", "skills", "storeId"],
    "properties": {
      "name": {"type": "string", "minLength": 1},
      "email": {"type": "string", "format": "email"},
      "username": {"type": "string", "pattern": "^[a-zA-Z0-9_]{3,20}$"},
      "password": {"type": "string", "minLength": 8},
      "dateOfContract": {"type": "string", "format": "date-time"},
      "skills": {
        "type": "array",
        "items": {
          "enum": ["MachineryDriving", "WritingReports", "CustomerRelationships"]
        },
        "maxItems": 3
      },
      "storeId": {"type": "string", "pattern": "^store:.*"}
    }
  }
}
```

---

## 11. Notas de Implementación

1. **Timestamp**: Considerar agregar `createdAt` y `updatedAt` a todas las entidades
2. **Soft Delete**: Opcional agregar flag `isDeleted` para borrado lógico
3. **Auditoría**: Mantener log de cambios (quién cambió qué, cuándo)
4. **Caché**: Considerar IndexedDB en cliente para datos frecuentes
5. **Paginación**: Para entidades con >100 items, implementar paginación NGSI-v2
