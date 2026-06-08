# Demo: Automatización de Evaluación - Derecho Comercial

Sistema de evaluación de casos empresariales que determina si un cliente necesita asesoría legal especializada.

## Estructura del Proyecto

```
demoEmail/
├── frontend/
│   ├── index.html          # Formulario de evaluación
│   ├── styles.css           # Estilos corporativos
│   └── script.js            # Lógica de evaluación y envío
├── backend/
│   ├── server.py            # Servidor Flask
│   ├── requirements.txt     # Dependencias Python
│   └── .env                 # Credenciales Gmail (no subir a repositorio)
├── data/
│   └── respuestas.xlsx      # Excel generado automáticamente
└── README.md
```

## Requisitos

- Python 3.8+
- pip
- Cuenta de Gmail con verificación en 2 pasos activada

## Instalación

### 1. Instalar dependencias

```bash
cd backend
pip install -r requirements.txt
```

### 2. Configurar credenciales de Gmail

Crear archivo `backend/.env` con el siguiente contenido:

```
EMAIL_USER=tu_correo@gmail.com
EMAIL_PASS=xxxx xxxx xxxx xxxx
```

**¿Cómo obtener la contraseña de aplicación?**

1. Ve a https://myaccount.google.com/security
2. Activa la **Verificación en 2 pasos** (si no la tienes activa)
3. Ve a https://myaccount.google.com/apppasswords
4. Crea una nueva contraseña de aplicación
5. Copia la contraseña de 16 caracteres y pégala en `EMAIL_PASS`

### 3. Arrancar el servidor

```bash
cd backend
python server.py
```

El servidor arranca en `http://localhost:5000`

### 4. Abrir el formulario

Abrir `frontend/index.html` en tu navegador (doble clic o arrastrar al navegador).

## Uso

1. El usuario ingresa sus datos de contacto (nombre, celular, correo)
2. Responde 10 preguntas sobre su situación empresarial
3. El sistema calcula un puntaje (0-10)
4. Se muestra el resultado según el puntaje:
   - **6-10 puntos**: Asesoría necesaria
   - **4-5 puntos**: Se recomienda vigilancia
   - **0-3 puntos**: No es necesaria la asesoría
5. Se envía un correo electrónico con la evaluación al correo del usuario
6. Se guarda un registro en `data/respuestas.xlsx`

## Funcionamiento sin email

Si no se configura el archivo `.env`, el servidor funciona igual pero no envía correos. Se muestra un mensaje en consola:

```
⚠️  Variables de entorno de email no configuradas. Se omite envío.
```

## API Endpoints

| Método | Ruta | Descripción |
|--------|------|-------------|
| POST | `/evaluar` | Recibe evaluación y procesa |
| GET | `/health` | Verifica estado del servidor |

### Ejemplo de petición POST

```json
{
    "nombre": "Juan Pérez",
    "celular": "555-123-4567",
    "correo": "juan@ejemplo.com",
    "puntaje": 7
}
```

## Tecnologías

- **Frontend**: HTML5, CSS3, JavaScript vanilla
- **Backend**: Python, Flask
- **Excel**: openpyxl
- **Email**: SMTP Gmail (puerto 465, SSL)
