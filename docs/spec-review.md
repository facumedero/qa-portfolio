# Revisión de especificación (antes de codear)

Ejemplo de cómo revisar una spec funcional para detectar errores antes de implementar.

## Spec original (ejemplo)

> **Feature: Recuperar contraseña**
> El usuario puede pedir un email para restablecer su contraseña. El link expira pronto. La nueva contraseña tiene que ser segura. Después de cambiarla, el usuario queda logueado.

## Problemas detectados

| # | Tipo | Hallazgo | Pregunta / Propuesta |
|---|------|----------|----------------------|
| 1 | Ambigüedad | "Expira pronto" no define un tiempo | ¿Cuántos minutos? Proponer 30 min y testear el borde (29, 30, 31) |
| 2 | Ambigüedad | "Contraseña segura" no tiene reglas | Definir longitud mínima, caracteres requeridos y lista de contraseñas prohibidas |
| 3 | Caso faltante | No dice qué pasa si el email no está registrado | Responder igual en ambos casos para no filtrar qué cuentas existen |
| 4 | Caso faltante | No dice si el link se puede usar más de una vez | Debería ser de un solo uso |
| 5 | Caso faltante | Qué pasa si se piden varios links seguidos | Invalidar los anteriores y limitar la cantidad de pedidos por hora |
| 6 | Seguridad | Quedar logueado tras el cambio | Cerrar las demás sesiones activas del usuario |
| 7 | Contradicción | Se pide "email" pero no hay validación de formato | Definir validación y mensaje de error |
| 8 | No testeable | "Seguro" y "pronto" no se pueden verificar | Reescribir con criterios medibles |
| 9 | Dependencia | No menciona el servicio de envío de emails | Definir qué pasa si el envío falla y cómo se reintenta |
| 10 | Accesibilidad / i18n | No indica idioma del email | Definir idiomas soportados |

## Criterios de aceptación propuestos

- Dado un email registrado, cuando pide recuperar contraseña, entonces recibe un email con un link válido por 30 minutos.
- Dado un email no registrado, cuando pide recuperar contraseña, entonces ve el mismo mensaje de confirmación y no se envía email.
- Dado un link ya usado o vencido, cuando lo abre, entonces ve un mensaje de link inválido y puede pedir uno nuevo.
- Dada una contraseña que no cumple las reglas, cuando intenta guardarla, entonces ve qué regla falla.
- Dado un cambio exitoso, entonces las demás sesiones del usuario se cierran.

## Resultado
10 hallazgos antes de escribir una línea de código. Corregirlos en la spec es mucho más barato que corregirlos en producción.
