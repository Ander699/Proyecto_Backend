# Ejercicio 3

**Enunciado:** Imagina que estás desarrollando una app de pedidos de comida. Describe qué haría el backend cuando un usuario realiza un pedido.

**Solución:**

Cuando un usuario hace un pedido, el backend haría lo siguiente:

1. Recibe la solicitud del frontend con los datos del pedido (usuario, restaurante, platos, dirección).

2. Verifica que el usuario esté autenticado.

3. Guarda el pedido en la base de datos.

4. Actualiza el stock de los productos si es necesario.

5. Envía una notificación al restaurante (simulado).

6. Calcula el total a pagar.

7. Devuelve al frontend una respuesta con el número de pedido y estado "En preparación".

El backend es el que maneja la lógica de negocio y la persistencia de datos.