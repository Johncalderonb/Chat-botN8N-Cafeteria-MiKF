# Registro de Evidencias — DeliveryBot Cafetería MiKF Girón

**Proyecto:** Proyecto_DeliveryBot_CalderonBarragan
**Autor:** John Faver Calderón Barragán
**Fecha de la prueba:** _[completar]_

## Cómo cargar las capturas (léelo primero)

Este documento **ya tiene todas las imágenes referenciadas** con una ruta y
un nombre de archivo fijo. No necesitas editar el markdown: solo debes
crear la carpeta `evidencias/` junto a este archivo, y dentro tres
subcarpetas (`cliente/`, `cocina/`, `sheets/`). Guarda cada captura con el
nombre EXACTO que se indica debajo de cada punto — apenas el archivo exista
con ese nombre, la imagen aparece sola al abrir el `.md` (en GitHub, VS
Code, Obsidian, o al convertirlo a PDF/Word).

```
tu-repositorio/
├── REGISTRO_EVIDENCIAS.md   <- este archivo
└── evidencias/
    ├── workflows/
    │   ├── 01-flujo-cliente.png
    │   ├── 02-flujo-cocina.png
    │   └── 03-flujo-notificaciones.png
    ├── cliente/
    │   ├── 01-registro-nombre.png
    │   ├── 02-menu-principal.png
    │   ├── 03-categoria.png
    │   ├── 04-cantidad.png
    │   ├── 05-agregado-carrito.png
    │   ├── 06-segundo-producto.png
    │   ├── 07-resumen-pago.png
    │   ├── 08-pago-confirmado.png
    │   ├── 09-consulta-puntos.png
    │   └── 10-agradecimiento-entrega.png
    ├── cocina/
    │   ├── 01-notificacion-pedido.png
    │   ├── 02-menu-principal.png
    │   ├── 03-pendientes.png
    │   ├── 04-detalle-pedido.png
    │   ├── 05-estado-preparacion.png
    │   ├── 06-estado-camino.png
    │   ├── 07-estado-entregado.png
    │   ├── 08-historial.png
    │   ├── 09-inventario.png
    │   └── 10-puntos-clientes.png
    └── sheets/
        ├── 01-menu.png
        ├── 02-pedidos.png
        ├── 03-usuarios.png
        └── 04-sessions.png
```

**Tip:** si tu editor lo permite, arrastra las capturas directo a la
carpeta correspondiente y solo renómbralas — no hace falta abrir este
archivo para nada más que revisar el resultado final.

---

## 1. Arquitectura del proyecto

| Workflow | Función |
|---|---|
| **01 - Cliente Pedidos** | Conversación con el cliente: registro, menú, carrito, pago simulado, notificación a cocina |
| **02 - Cocina Estados** | Panel de gestión: pedidos pendientes, historial, cambio de estado, inventario, puntos |
| **03 - Reporte Diario** | Reporte automático de ventas al final del día |

Para cada workflow, abre el canvas en n8n, acomoda los nodos de forma que se
vea todo el recorrido sin cruces (puedes usar el botón de auto-organizar o
acomodarlos a mano), y toma una captura de pantalla completa.

| # | Flujo | Captura |
|---|---|---|
| 1.1 | **Flujo del CLIENTE** — desde el Telegram Trigger hasta la notificación a cocina | ![Flujo cliente](evidencias/workflows/01-flujo-cliente.png) |
| 1.2 | **Flujo de COCINA** — desde el Telegram Trigger hasta la notificación de cambio de estado al cliente | ![Flujo cocina](evidencias/workflows/02-flujo-cocina.png) |
| 1.3 | **Flujo de NOTIFICACIONES** — el reporte diario automático (workflow 03) | ![Flujo notificaciones](evidencias/workflows/03-flujo-notificaciones.png) |

---

## 2. Flujo del CLIENTE — bot @N8nk4john_bot

| # | Paso | Captura |
|---|---|---|
| 2.1 | **Registro de usuario nuevo** — el bot pide el nombre antes de continuar | ![Registro](evidencias/cliente/01-registro-nombre.png) |
| 2.2 | **Menú principal** con botones de categorías | ![Menú principal](evidencias/cliente/02-menu-principal.png) |
| 2.3 | **Selección de categoría** — lista de productos con botones | ![Categoría](evidencias/cliente/03-categoria.png) |
| 2.4 | **Selección de cantidad** | ![Cantidad](evidencias/cliente/04-cantidad.png) |
| 2.5 | **Producto agregado al carrito** | ![Agregado](evidencias/cliente/05-agregado-carrito.png) |
| 2.6 | **Segundo producto agregado** (carrito con varios ítems) | ![Segundo producto](evidencias/cliente/06-segundo-producto.png) |
| 2.7 | **Resumen del pedido y método de pago** | ![Resumen y pago](evidencias/cliente/07-resumen-pago.png) |
| 2.8 | **Pago simulado y confirmación del pedido** | ![Pago confirmado](evidencias/cliente/08-pago-confirmado.png) |
| 2.9 | **Consulta de puntos** (cliente recurrente) | ![Puntos](evidencias/cliente/09-consulta-puntos.png) |
| 2.10 | **Agradecimiento al entregar el pedido** | ![Agradecimiento](evidencias/cliente/10-agradecimiento-entrega.png) |

---

## 3. Flujo de COCINA — bot @cafeteria_mikf_giron_cocina_bot

| # | Paso | Captura |
|---|---|---|
| 3.1 | **Notificación automática de pedido nuevo** | ![Notificación](evidencias/cocina/01-notificacion-pedido.png) |
| 3.2 | **Menú principal del panel** | ![Menú cocina](evidencias/cocina/02-menu-principal.png) |
| 3.3 | **Lista de pedidos pendientes** | ![Pendientes](evidencias/cocina/03-pendientes.png) |
| 3.4 | **Detalle de un pedido** (producto, total, pago, estado) | ![Detalle](evidencias/cocina/04-detalle-pedido.png) |
| 3.5 | **Cambio de estado — Preparación** | ![Preparación](evidencias/cocina/05-estado-preparacion.png) |
| 3.6 | **Cambio de estado — En camino** | ![En camino](evidencias/cocina/06-estado-camino.png) |
| 3.7 | **Cambio de estado — Entregado** | ![Entregado](evidencias/cocina/07-estado-entregado.png) |
| 3.8 | **Historial de pedidos** | ![Historial](evidencias/cocina/08-historial.png) |
| 3.9 | **Inventario** | ![Inventario](evidencias/cocina/09-inventario.png) |
| 3.10 | **Puntos de clientes** | ![Puntos clientes](evidencias/cocina/10-puntos-clientes.png) |

---

## 4. Evidencia en Google Sheets

| # | Hoja | Captura |
|---|---|---|
| 4.1 | **MENU** — productos, precios, categorías, stock | ![Menu sheet](evidencias/sheets/01-menu.png) |
| 4.2 | **PEDIDOS** — al menos un pedido completo registrado | ![Pedidos sheet](evidencias/sheets/02-pedidos.png) |
| 4.3 | **USUARIOS** — clientes registrados con sus puntos | ![Usuarios sheet](evidencias/sheets/03-usuarios.png) |
| 4.4 | **SESSIONS** — estado de la conversación guardado | ![Sessions sheet](evidencias/sheets/04-sessions.png) |

---

## 5. Reporte diario automático (opcional)

Si se ejecuta manualmente el workflow `03 - Reporte Diario`, guarda la
captura como `evidencias/sheets/05-reporte-diario.png` y descomenta la
siguiente línea quitando el `<!--` y `-->`:

<!-- ![Reporte diario](evidencias/sheets/05-reporte-diario.png) -->

---

## 6. Conclusiones

_[Espacio para redactar una breve conclusión sobre el funcionamiento del
sistema, dificultades encontradas y aprendizajes.]_
