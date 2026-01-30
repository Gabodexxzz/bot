# Bot de migración Google → Microsoft (Teams)

Bot en Python para Microsoft Teams que responde preguntas frecuentes sobre la migración desde Google Workspace a Microsoft 365.

## Qué hace
- Responde FAQs comunes (Drive → OneDrive/SharePoint, Docs → Word, etc.).
- Sugiere preguntas relacionadas si no encuentra coincidencia.
- Listo para publicar en Azure Bot Service + App Service.

## Requisitos
- Python 3.10+
- Cuenta de Azure con permisos para crear Bot Channels Registration y App Service.

## Configuración local
1. Crear un entorno virtual y activar:
   ```bash
   python -m venv .venv
   source .venv/bin/activate
   ```
2. Instalar dependencias:
   ```bash
   pip install -r requirements.txt
   ```
3. Copiar variables de entorno:
   ```bash
   cp .env.example .env
   ```
4. Completar `MicrosoftAppId` y `MicrosoftAppPassword` (desde Azure Bot Service).
5. Ejecutar:
   ```bash
   python -m app.app
   ```

## Probar en local (sin Emulator)
Puedes probar el bot en modo consola (no usa red ni Bot Framework Emulator):
```bash
python -m app.local_console
```
Escribe una pregunta y presiona Enter.

## Endpoints
- POST `/api/messages` (Bot Framework)
- GET `/health`

## Publicación en Azure (resumen)
1. Crear un **Azure Bot** (Bot Channels Registration o Web App Bot).
2. Crear un **App Service** (Linux) para alojar el bot.
3. Configurar variables de entorno en App Service:
   - `MicrosoftAppId`
   - `MicrosoftAppPassword`
   - `PORT` (opcional, Azure normalmente inyecta `PORT`)
4. Desplegar el código (ZIP Deploy o GitHub Actions).
5. En el recurso del bot, configurar el **Messaging endpoint**:
   - `https://TU_DOMINIO.azurewebsites.net/api/messages`
6. En **Channels**, agregar **Microsoft Teams**.

## Personalizar FAQs
Edita `app/data/faq_data.py` para agregar o ajustar preguntas, respuestas y palabras clave.

## Notas
- Este bot no busca archivos reales; responde con guías y comparativas.
- Para respuestas personalizadas por usuario o búsqueda real, se requiere integrar Microsoft Graph.
