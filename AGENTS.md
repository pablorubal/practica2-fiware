# AGENTS.md - Guía de Flujo GitHub Flow

## Propósito

Este documento establece el protocolo de comunicación con el agente de IA para implementar la Práctica 2 usando **GitHub Flow** y **Modo Plan/Agente**.

## Modo Plan vs. Modo Agente

### Modo Plan
- **Cuándo**: Antes de implementar un issue/feature
- **Qué hace el agente**: Elabora planes detallados, propuestas arquitectónicas, listas de tareas
- **Qué hace el usuario**: Valida, comenta, aprueba o pide cambios
- **Entrega**: Documentación, diagramas, especificaciones (NO código)

### Modo Agente
- **Cuándo**: Después de validar el plan en Modo Plan
- **Qué hace el agente**: Implementa, crea ramas, hace commits, abre PRs, mergea
- **Qué hace el usuario**: Revisa resultados, solicita ajustes, aprueba PR
- **Entrega**: Código, commits en git, branches, pull requests

## Flujo GitHub Flow Implementado

```
┌─ Modo Plan ─────────────────────────────────┐
│ 1. Usuario describe feature/issue           │
│ 2. Agente elabora plan detallado            │
│ 3. Usuario valida y aprueba                 │
└─────────────────────────────────────────────┘
                    ↓
┌─ Modo Agente (Issue + Branch) ──────────────┐
│ 4. Agente crea issue en GitHub              │
│ 5. Agente crea rama (feature/*)             │
│ 6. Agente implementa con commits            │
│ 7. Agente hace push a origin/feature/*      │
└─────────────────────────────────────────────┘
                    ↓
┌─ Modo Agente (PR + Merge) ──────────────────┐
│ 8. Agente crea Pull Request                 │
│ 9. Usuario/Agente revisan y aprueban        │
│ 10. Agente mergea a main (o solicita merge) │
│ 11. Agente sincroniza origin/main           │
└─────────────────────────────────────────────┘
                    ↓
┌─ Documentación ─────────────────────────────┐
│ 12. Agente actualiza PRD/architecture/      │
│     data_model según lo implementado        │
│ 13. Commit: "docs: actualizar después #XX"  │
└─────────────────────────────────────────────┘
```

## Documentos Maestros (Actualizar después de cada Issue)

Estos tres archivos son la **fuente de verdad** del proyecto y DEBEN actualizarse después de completar cada issue:

### 1. **PRD.md** (Product Requirements Document)
- **Cuándo actualizar**: Cuando cambian requisitos funcionales
- **Qué updatizar**:
  - Nuevas User Stories completadas
  - Requisitos cubiertos (marcar como ✅ completado)
  - Cambios de criterios de aceptación

### 2. **architecture.md** (Arquitectura Técnica)
- **Cuándo actualizar**: Cuando se agregan componentes, mejoras o cambios técnicos
- **Qué actualizar**:
  - Stack tecnológico (nuevas librerías)
  - Flujos de datos (nuevos endpoints, cambios API)
  - Diagrama de arquitectura (si cambiar significativamente)
  - Consideraciones de rendimiento/seguridad

### 3. **data_model.md** (Modelo de Datos)
- **Cuándo actualizar**: Cuando se agregan/modifican entidades, atributos, validaciones
- **Qué actualizar**:
  - Nuevos atributos en entidades
  - Nuevas restricciones
  - Cambios en relaciones
  - Nuevos índices MongoDB
  - Ejemplos de instancias (si aplica)

## Plantilla de Solicitud de Implementación (Modo Plan)

Cuando solicites una nueva feature/issue, usa esta estructura:

```
**Solicitante**: [Quién solicita]
**Modo**: Plan
**Objetivo**: [Resumen de qué hacer]

**Contexto**:
[Explicar el "por qué"]

**Aceptación**:
1. [Criterio 1]
2. [Criterio 2]
3. [Criterio 3]

**Notas**:
- [Dependencia 1]
- [Consideración 1]
```

## Plantilla de Solicitud de Implementación (Modo Agente)

```
**Solicitante**: [Usuario]
**Modo**: Agente
**Plan**: [Referencia a plan validado]
**Acción**: [Crear rama | Implementar | Mergear]

**Detalles**:
[Instrucciones específicas o clarificaciones]
```

## Comandos Git Esperados

El agente ejecutará estos comandos en secuencia:

```bash
# 1. Crear rama local
git checkout -b feature/description-of-feature

# 2. Realizar cambios de código

# 3. Commit(s) con mensajes claros
git add .
git commit -m "feat: descripción breve de cambio"
# Se pueden hacer múltiples commits

# 4. Push a origin
git push origin feature/description-of-feature

# 5. Crear Pull Request (en GitHub)
# Puede ser manual o automático

# 6. Mergear PR a main (una vez aprobado)
git checkout main
git pull origin main
git merge feature/description-of-feature
git push origin main

# 7. Limpiar rama
git branch -d feature/description-of-feature
git push origin --delete feature/description-of-feature
```

## Convención de Nombres

### Ramas
- `feature/user-story-XX-description`: Features nuevas
- `bugfix/issue-XX-description`: Arreglos
- `docs/update-architecture`: Documentación
- `refactor/component-cleanup`: Refactorización

Ejemplo: `feature/us-001-employee-crud`

### Commits
- `feat: descripción` - Feature nueva
- `fix: descripción` - Bug fix
- `docs: descripción` - Documentación
- `refactor: descripción` - Refactorización
- `style: descripción` - Formato, sin cambio lógico
- `test: descripción` - Tests

Ejemplo: `feat: implementar CRUD de empleados en API`

### Pull Requests
```
Título: [#XX] Descripción breve (máximo 50 chars)

Descripción:
Cerrar #XX

## Cambios
- [x] Cambio 1
- [x] Cambio 2

## Verificación
- [x] Tests pasan
- [x] No hay errores de linting
- [x] Documentación actualizada
```

## Checkpoints de Calidad

Antes de mergear, verificar:

- ✅ Código sigue PEP 8 (Python) / estándar (HTML/CSS/JS)
- ✅ Tests pasan (si aplica)
- ✅ No hay errores de console en navegador
- ✅ Funcionalidad cumple con criterios de aceptación
- ✅ PRD/architecture/data_model actualizados
- ✅ requirements.txt actualizado (si hay nuevas dependencias)
- ✅ README.md refleja cambios (si aplica)

## Repositorio GitHub

**Propósito de Issues**:
- Cada issue = 1 User Story o 1 feature discreta
- Descripción clara con criterios de aceptación
- Etiquetas: `feature`, `bug`, `docs`, `enhancement`
- Asignación clara

**Propósito de PRs**:
- Referencia el issue: "Closes #XX"
- Descripción de cambios implementados
- Checklist de verificación

## Actualización de Documentación (Post-Issue)

Después de mergear cada issue/PR:

```
1. Agente actualiza PRD.md con User Stories completadas
   → Ejemplo: Marcar US-001 como ✅ COMPLETADA

2. Agente actualiza architecture.md con cambios técnicos
   → Ejemplo: Agregar nuevo endpoint en tabla de rutas

3. Agente actualiza data_model.md con cambios de entidades
   → Ejemplo: Nuevos atributos en Product

4. Commit final: "docs: actualizar después de cerrar #XX"

5. Push a main
```

## Ejemplo de Ciclo Completo (Ítem de Inicio)

### User Story: US-001 Gestión de Empleados

**Paso 1: Modo Plan (primera vez)**
```
Usuario: "Actúa en Modo Plan. Quiero that sistema pueda crear/leer/actualizar/eliminar empleados."
Agente: [Genera especificación detallada]
Usuario: "Aprobado"
```

**Paso 2: Modo Agente - Create Issue**
```
Usuario: "Modo Agente. Crea issue en GitHub para US-001."
Agente: [Crea issue #1 en GitHub]
```

**Paso 3: Modo Agente - Crear Rama**
```
Usuario: "Crea rama feature/us-001-employee-crud"
Agente: 
  git checkout -b feature/us-001-employee-crud
  git push origin feature/us-001-employee-crud
```

**Paso 4: Modo Agente - Implementar**
```
Usuario: "Implementa US-001: endpoints CRUD en Flask"
Agente: [Crea app.py, models.py, validadores, etc.]
  git add .
  git commit -m "feat: implementar CRUD de empleados"
  git push origin feature/us-001-employee-crud
```

**Paso 5: Modo Agente - PR + Merge**
```
Usuario: "Crea PR para mergear a main"
Agente: [Crea PR, usuario lo revisa, agente lo mergea]
  git checkout main
  git pull origin main
  git merge feature/us-001-employee-crud
  git push origin main
```

**Paso 6: Documentación**
```
Usuario: "Actualiza documentación"
Agente: [Actualiza PRD.md, architecture.md, data_model.md]
  ✅ PRD.md: Marcar US-001 como COMPLETADA
  ✅ architecture.md: Agregar endpoints CRUD
  ✅ data_model.md: Sin cambios (ya estaban especificados)
  git add PRD.md architecture.md data_model.md
  git commit -m "docs: actualizar después de cerrar #1 (US-001)"
  git push origin main
```

## Criterios de Éxito del Proyecto

El proyecto se considera **completo** cuando:

- ✅ Todos los issues del roadmap están cerrados y mergeados
- ✅ Todas las User Stories están implementadas (PRD.md = 100% ✅)
- ✅ Todos los tests pasan
- ✅ No hay errores en console de navegador
- ✅ PRD.md, architecture.md, data_model.md reflejan la realidad
- ✅ README.md tiene instrucciones claras
- ✅ requirements.txt está actualizado
- ✅ .gitignore correcto (sin .venv, __pycache__)
- ✅ ZIP creado con `git archive` para entrega

## Troubleshooting Común

### "Agente, la rama está desactualizada"
```bash
git fetch origin
git rebase origin/main
# O merge si prefieres:
git merge origin/main
```

### "Necesito rollback de último commit"
```bash
git revert HEAD  # Crea nuevo commit que revierte cambios
# O si no está pusheado aún:
git reset --soft HEAD~1  # Deshace commit, mantiene cambios
```

### "Hay conflicto de merge"
```bash
# Resolver manualmente los conflictos en archivos
# Luego:
git add .
git commit -m "fix: resolver conflictos de merge"
git push
```

## Comunicación con Agente

### Para cambiar a Modo Plan
```
"Cambia a Modo Plan. [Describe feature/issue]"
```

### Para cambiar a Modo Agente
```
"Cambia a Modo Agente. [Describe acción específica]"
```

### Para solicitar verificación
```
"¿Está el código listo para mergear? Hazme un checklist de calidad."
```

---

**Última actualización**: Inicio del proyecto (Marzo 2026)  
**Responsable**: Sistema de Agentes IA  
**Próxima revisión**: Después de completar Issue #1
