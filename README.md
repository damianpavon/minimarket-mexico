# Minimarket México - E-commerce Platform

Una plataforma completa de e-commerce para minimarket construida con Django y MySQL.

## Características

### 🛒 Funcionalidades de E-commerce
- **Catálogo de Productos**: Gestión completa de productos con categorías, marcas y promociones
- **Carrito de Compras**: Carrito basado en sesiones con gestión de cantidades
- **Proceso de Checkout**: Múltiples métodos de pago (efectivo, transferencias, pasarelas)
- **Gestión de Pedidos**: Seguimiento de estados de pedidos y logística
- **Búsqueda y Filtrado**: Búsqueda por nombre, filtrado por categoría, marca y promociones

### 👥 Sistema de Usuarios y Roles
- **Cliente**: Navegación, compras y gestión de cuenta
- **Empleado**: Gestión de productos, inventario y pedidos
- **Administrador**: Acceso completo al sistema y reportes

### 📊 Dashboard y Reportes
- **Gestión de Inventario**: Alertas automáticas de stock bajo por email
- **Reportes**: Ventas por período, productos más vendidos, inventario
- **Interfaz de Administración**: Panel personalizado para gestión interna

### 📧 Sistema de Notificaciones
- **Alertas de Stock**: Notificaciones automáticas cuando el stock es bajo
- **Confirmaciones de Pedido**: Emails de confirmación al crear pedidos
- **Actualizaciones de Estado**: Notificaciones cuando cambia el estado del pedido

## Tecnologías Utilizadas

- **Backend**: Django 5.2.6
- **Base de Datos**: MySQL
- **Frontend**: HTML5, CSS3, JavaScript, Bootstrap 5
- **Imágenes**: Pillow para manejo de imágenes de productos
- **Email**: SMTP (Gmail) para notificaciones

## Instalación y Configuración

### Prerrequisitos
- Python 3.8+
- MySQL Server
- Git

### Instalación

1. **Clonar el repositorio**
   ```bash
   git clone https://github.com/your-username/minimarket-mexico.git
   cd minimarket-mexico
   ```

2. **Crear entorno virtual**
   ```bash
   python -m venv venv
   # En Windows:
   venv\Scripts\activate
   # En Linux/Mac:
   source venv/bin/activate
   ```

3. **Instalar dependencias**
   ```bash
   pip install -r requirements.txt
   ```

4. **Configurar base de datos MySQL**
   - Crear base de datos: `minimarket_mexico`
   - Actualizar configuración en `minimarket/settings.py`

5. **Ejecutar migraciones**
   ```bash
   python manage.py makemigrations
   python manage.py migrate
   ```

6. **Crear superusuario**
   ```bash
   python manage.py createsuperuser
   ```

7. **Ejecutar servidor de desarrollo**
   ```bash
   python manage.py runserver
   ```

## Configuración de Producción

### Variables de Entorno
Crear archivo `.env` en la raíz del proyecto:

```env
SECRET_KEY=your-production-secret-key
DEBUG=False
DB_NAME=minimarket_mexico
DB_USER=your_db_user
DB_PASSWORD=your_db_password
DB_HOST=localhost
DB_PORT=3306
EMAIL_HOST_USER=your-email@gmail.com
EMAIL_HOST_PASSWORD=your-app-password
ADMIN_EMAIL=admin@minimarketmexico.com
```

### Configuración de Email
Para usar Gmail SMTP:
1. Habilitar autenticación de 2 factores
2. Generar contraseña de aplicación
3. Usar la contraseña de aplicación en `EMAIL_HOST_PASSWORD`

## Estructura del Proyecto

```
minimarket-mexico/
├── accounts/          # Gestión de usuarios y autenticación
├── products/          # Catálogo de productos
├── orders/            # Gestión de pedidos
├── cart/              # Carrito de compras
├── dashboard/         # Panel de administración
├── minimarket/        # Configuración del proyecto
├── templates/         # Plantillas HTML
├── static/            # Archivos estáticos (CSS, JS, imágenes)
├── media/             # Archivos multimedia subidos
└── requirements.txt   # Dependencias Python
```

## Modelos de Datos

### Usuario Personalizado
- Roles: admin, employee, customer
- Campos adicionales: teléfono, dirección

### Producto
- Información básica: nombre, descripción, precio, stock
- Categorización: categoría, marca
- Promociones: descuentos temporales
- Imágenes y especificaciones

### Pedido
- Estados: pendiente, preparando, en camino, entregado
- Métodos de pago y envío
- Items del pedido con cantidades y precios

## API Endpoints

### Productos
- `GET /products/` - Lista de productos
- `GET /products/<id>/` - Detalle de producto
- `POST /products/` - Crear producto (admin/employee)

### Carrito
- `GET /cart/` - Ver carrito
- `POST /cart/add/<product_id>/` - Agregar al carrito
- `POST /cart/update/<item_id>/` - Actualizar cantidad
- `POST /cart/remove/<item_id>/` - Remover del carrito

### Pedidos
- `GET /orders/` - Lista de pedidos del usuario
- `GET /orders/<id>/` - Detalle de pedido
- `POST /orders/checkout/` - Crear pedido

### Dashboard (Admin/Employee)
- `GET /dashboard/` - Panel principal
- `GET /dashboard/products/` - Gestión de productos
- `GET /dashboard/orders/` - Gestión de pedidos
- `GET /dashboard/reports/` - Reportes

## Pruebas

Ejecutar pruebas unitarias:
```bash
python manage.py test
```

## Despliegue

### Usando Docker (Recomendado)
```bash
# Construir imagen
docker build -t minimarket-mexico .

# Ejecutar contenedor
docker run -p 8000:8000 minimarket-mexico
```

### Servidor Tradicional
- Usar Gunicorn como WSGI server
- Configurar Nginx como proxy reverso
- Configurar SSL con Let's Encrypt

## Contribución

1. Fork el proyecto
2. Crear rama de feature (`git checkout -b feature/AmazingFeature`)
3. Commit cambios (`git commit -m 'Add some AmazingFeature'`)
4. Push a la rama (`git push origin feature/AmazingFeature`)
5. Abrir Pull Request

## Licencia

Este proyecto está bajo la Licencia MIT - ver el archivo [LICENSE](LICENSE) para más detalles.

## Contacto

- **Autor**: Tu Nombre
- **Email**: tu-email@example.com
- **Proyecto**: [GitHub](https://github.com/your-username/minimarket-mexico)

---

¡Gracias por usar Minimarket México! 🇲🇽
