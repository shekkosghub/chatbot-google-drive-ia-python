# Chatbot con Google Drive e IA en Python

Código del artículo [Chatbot con Google Drive: cómo responder preguntas de clientes con IA y ahorrar horas de soporte](https://elblogdeia.blog/?p=2136).

El ejemplo recupera un fragmento mediante búsqueda léxica, conserva su fuente y permite generar una respuesta con la API de OpenAI. Incluye exportación de un Google Doc autorizado.

## Requisitos

Python 3.10 o superior. No requiere paquetes externos. La demostración local usa documentos ficticios y funciona sin credenciales.

## Prueba local

```bash
python3 chatbot.py --pregunta "devoluciones"
python3 chatbot.py --pregunta "garantía"
python3 -m unittest -v
```

La primera consulta devuelve la fuente y su texto. La segunda devuelve null porque no hay coincidencias. La búsqueda compara palabras exactas y puede fallar con sinónimos o puntuación.

## Generación con OpenAI

Configura OPENAI_API_KEY en el entorno y ejecuta:

```bash
python3 chatbot.py --pregunta "devoluciones" --ai
```

Puedes seleccionar un modelo disponible en tu cuenta con OPENAI_MODEL. La API tiene su propia facturación. El contexto se envía al proveedor, así que revisa y anonimiza los datos antes de usarlo.

## Exportar un documento de Drive

Obtén un token OAuth vigente con acceso al archivo autorizado y permisos mínimos. Configura GOOGLE_DRIVE_ACCESS_TOKEN en el entorno y ejecuta:

```bash
python3 chatbot.py --drive-file-id ID_DEL_DOCUMENTO --pregunta "devoluciones"
```

Añade --ai para generar una respuesta con el contenido exportado. Usa documentos aprobados y evita incluir información personal o confidencial. No guardes tokens ni claves en el repositorio.

## Límites y pruebas

La exportación usa files.export para documentos nativos de Google Workspace. El token debe obtenerse mediante tu flujo OAuth y renovarse cuando caduque. Las pruebas incluidas simulan las llamadas HTTP y no requieren credenciales. Para producción, añade control de permisos, actualización de fuentes, evaluación de respuestas y derivación humana.

## Licencia

MIT. Consulta [LICENSE](LICENSE).
