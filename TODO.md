# TODO: Proyecto Minimarket Online

## Fase 1: Configuración del Proyecto ✅
- [x] Crear entorno virtual
- [x] Instalar dependencias (Django, mysqlclient, Pillow, etc.)
- [x] Configurar base de datos MySQL
- [x] Crear proyecto Django
- [x] Crear apps: accounts, products, orders, cart, dashboard
- [x] Configurar settings.py completo
- [x] Ejecutar migraciones iniciales
- [x] Crear superusuario admin

## Fase 2: Modelos de Base de Datos y Migraciones ✅
- [x] Modelo de Usuario personalizado con roles (Admin, Empleado, Cliente)
- [x] Modelos Product, Category, Brand, Promotion
- [x] Modelos Order, OrderItem, Cart, CartItem
- [x] Modelos ShippingAddress, PaymentMethod
- [x] Ejecutar migraciones
- [x] Crear datos de ejemplo

## Fase 3: Autenticación y Gestión de Usuarios ✅
- [x] Implementar modelo de usuario personalizado y autenticación
- [x] Permisos basados en roles y vistas
- [x] Registro de usuario, login, gestión de perfil

## Fase 4: Catálogo de Productos ✅
- [x] Operaciones CRUD para productos (admin/empleado)
- [x] Manejo de subida de imágenes
- [x] Funcionalidad de búsqueda y filtrado (categoría, marca, promociones)
- [x] Gestión de stock con deducción automática en compra

## Fase 5: Carrito de Compras y Checkout ✅
- [x] Carrito basado en sesión
- [x] Agregar/quitar items, actualizar cantidades
- [x] Proceso de checkout: opciones de envío, selección de pago, creación de pedido
- [x] Preparar para múltiples pasarelas de pago (Stripe, PayPal, efectivo/transferencia)

## Fase 6: Gestión de Pedidos ✅
- [x] Actualizaciones de estado de pedidos (Pendiente, Preparando, En Tránsito, Entregado)
- [x] Logística: Entrega vs. Retiro, cálculo de costo de envío
- [x] Historial de pedidos para clientes

## Fase 7: Dashboard de Admin y Reportes ✅
- [x] Interfaz de admin personalizada para inventario, pedidos
- [x] Alertas de stock bajo por email (umbral configurable)
- [x] Reportes: Ventas por período, productos top, estado de inventario, nuevos clientes

## Fase 8: Plantillas Frontend y Archivos Estáticos ✅
- [x] Plantillas base, listado de productos, páginas de detalle
- [x] UI de carrito y checkout
- [x] Páginas de cuenta de usuario
- [x] Diseño responsivo con Bootstrap

## Fase 9: Características Adicionales ✅
- [x] Notificaciones por email (stock bajo, confirmaciones de pedido)
- [x] Pruebas unitarias y seguridad básica (CSRF, etc.)
- [x] Preparar para despliegue (ajustes de producción)

## Pruebas y Despliegue ✅
- [x] Probar la aplicación localmente (runserver, crear datos de prueba)
- [x] Verificar conexiones de BD, roles de usuario, funcionalidad de carrito
- [x] Implementar y probar integraciones de pago si es necesario
- [x] Desplegar en un servidor (ej: Heroku, AWS) con ajustes de producción
