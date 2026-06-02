# Ejercicio 2

**Enunciado:** Explica cómo funcionaría la comunicación entre frontend y backend cuando un usuario inicia sesión en una aplicación.

**Solución paso a paso:**

1. El usuario escribe su email y contraseña en el formulario del frontend (HTML + JavaScript).

2. El frontend envía una solicitud HTTP POST al backend con los datos (email y contraseña).

3. El backend recibe la solicitud en el servidor.

4. El backend verifica los datos:
   - Busca el usuario en la base de datos.
   - Compara la contraseña (de forma básica).

5. Si es correcto, el backend genera una respuesta con éxito (puede incluir un token simple).

6. El frontend recibe la respuesta y muestra "Bienvenido" o redirige a la página principal.

7. Si está mal, el backend devuelve un error (ej: 401 Unauthorized) y el frontend muestra "Datos incorrectos".

Esto es la comunicación típica cliente-servidor usando HTTP.