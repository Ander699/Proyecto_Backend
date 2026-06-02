# Ejercicio 7

**Enunciado:** Describe qué pasaría si un servidor falla al procesar una solicitud. ¿Qué tipo de código HTTP podría devolver?

**Solución:**

Si el servidor falla al procesar una solicitud:

1. El servidor detecta el error.
2. Devuelve un código de error al cliente (frontend).

**Códigos HTTP comunes:**
- **500 Internal Server Error**: Error general en el servidor.
- **404 Not Found**: No encontró el recurso pedido.
- **400 Bad Request**: Los datos enviados por el cliente están mal.
- **401 Unauthorized**: No tienes permiso (no iniciaste sesión).

El frontend recibe este código y puede mostrar un mensaje amigable al usuario como "Algo salió mal, intenta más tarde".