# Ejercicio 1

**Enunciado:** Una tienda online necesita guardar información de usuarios y productos. ¿Qué tipo de base de datos usarías (SQL o NoSQL) y por qué?

**Solución:**

Como estudiante principiante, elegiría una base de datos **SQL (relacional)** como MySQL o PostgreSQL.

**Razones:**
- Los usuarios tienen datos estructurados: nombre, email, contraseña, dirección.
- Los productos tienen datos estructurados: nombre, precio, descripción, stock.
- Necesito relaciones entre tablas: un usuario puede tener muchos pedidos, un pedido tiene muchos productos.
- SQL es bueno para mantener la integridad de los datos con claves primarias y foráneas.

**Ventajas de SQL en este caso:**
- Datos consistentes
- Fácil hacer consultas complejas (JOIN)
- Bueno para transacciones (ej: al comprar se actualiza stock)

Por ahora no usaría NoSQL porque los datos son muy estructurados y necesito relaciones fuertes.
