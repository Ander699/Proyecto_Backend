# Ejercicio 11

**Enunciado:** Explorar los diferentes tipos de protocolos Http, Tcp/Ip, y diferencias entre uno y otro.

**Solución:**

**TCP/IP:**
- Es un conjunto de protocolos (familia) que permite la comunicación entre computadoras en internet.
- TCP (Transmission Control Protocol): Asegura que los datos lleguen completos y en orden.
- IP (Internet Protocol): Se encarga de enviar los paquetes de datos a la dirección correcta.

**HTTP:**
- Es un protocolo de nivel más alto que se usa sobre TCP/IP.
- Se usa específicamente para transferir páginas web e información entre cliente y servidor.
- Es "stateless" (no guarda estado entre peticiones).

**Diferencias principales:**

1. **Nivel**: TCP/IP es la base (transporte), HTTP está arriba (aplicación).
2. **Propósito**: TCP/IP envía datos de forma confiable. HTTP es para web (peticiones GET, POST).
3. **Conexión**: TCP/IP maneja conexiones persistentes. HTTP normalmente hace una petición y recibe respuesta (aunque HTTP/2 mejora esto).

Ejemplo: Cuando abres una página web, primero TCP/IP conecta, luego HTTP pide el contenido.