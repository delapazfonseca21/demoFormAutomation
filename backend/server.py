import os
import sys
import io
import smtplib
from datetime import datetime
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart

sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')

from flask import Flask, request, jsonify
from flask_cors import CORS
from dotenv import load_dotenv
from openpyxl import Workbook, load_workbook

ENV_PATH = os.path.join(os.path.dirname(os.path.abspath(__file__)), '.env')
load_dotenv(ENV_PATH)

app = Flask(__name__, static_folder='../frontend', static_url_path='')
CORS(app)

DATA_DIR = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'data')
EXCEL_FILE = os.path.join(DATA_DIR, 'respuestas.xlsx')

EMAIL_USER = os.environ.get('EMAIL_USER', '')
EMAIL_PASS = os.environ.get('EMAIL_PASS', '')


def get_recomendacion(puntaje):
    if puntaje >= 6:
        return 'Asesoría Necesaria'
    elif puntaje >= 4:
        return 'Se Recomienda Vigilancia'
    else:
        return 'No es Necesaria la Asesoría'


def get_mensaje_email(nombre, puntaje, recomendacion):
    if puntaje >= 6:
        asunto = f'Resultado de su Evaluación - Asesoría Recomendada'
        color = '#c53030'
        icono = '🔴'
        titulo = 'Su caso requiere asesoría especializada'
        mensaje = 'Le recomendamos agendar una consulta con nuestro bufete para recibir orientación legal personalizada sobre su situación empresarial.'
    elif puntaje >= 4:
        asunto = f'Resultado de su Evaluación - Se Recomienda Vigilancia'
        color = '#d69e2e'
        icono = '🟡'
        titulo = 'Se recomienda estar pendiente'
        mensaje = 'Su caso presenta áreas de mejora. Le recomendamos estar atento a nuestro boletín jurídico para mantenerse informado sobre cambios relevantes que puedan afectar su negocio.'
    else:
        asunto = f'Resultado de su Evaluación - Sin Asesoría Necesaria'
        color = '#38a169'
        icono = '🟢'
        titulo = 'No es necesaria la asesoría en este momento'
        mensaje = 'Su situación actual está bien manejada. Continúe con sus buenas prácticas empresariales y no dude en contactarnos si surge alguna consulta.'

    html = f'''
    <!DOCTYPE html>
    <html>
    <head><meta charset="UTF-8"></head>
    <body style="margin:0; padding:0; background-color:#f5f7fa; font-family:'Segoe UI',Tahoma,Geneva,Verdana,sans-serif;">
        <table width="100%" cellpadding="0" cellspacing="0" style="background-color:#f5f7fa; padding:30px 0;">
            <tr>
                <td align="center">
                    <table width="600" cellpadding="0" cellspacing="0" style="background-color:#ffffff; border-radius:12px; overflow:hidden; box-shadow:0 2px 10px rgba(0,0,0,0.08);">
                        <!-- Header -->
                        <tr>
                            <td style="background:linear-gradient(135deg,#1a365d 0%,#2c5282 100%); padding:30px; text-align:center;">
                                <div style="font-size:36px;">&#9878;</div>
                                <h1 style="color:#ffffff; font-size:22px; margin:10px 0 5px 0; font-weight:600;">Bufete de Derecho Comercial</h1>
                                <p style="color:#ffffff; opacity:0.9; font-size:14px; margin:0;">Resultado de su evaluación</p>
                            </td>
                        </tr>
                        <!-- Resultado -->
                        <tr>
                            <td style="padding:40px 30px; text-align:center;">
                                <div style="font-size:56px; margin-bottom:15px;">{icono}</div>
                                <h2 style="color:{color}; font-size:24px; margin:0 0 15px 0;">{titulo}</h2>
                                <p style="color:#4a5568; font-size:16px; line-height:1.6; margin:0 0 25px 0;">{mensaje}</p>
                                <table cellpadding="0" cellspacing="0" style="margin:0 auto; background-color:#f8fafc; border-radius:10px; padding:20px 30px; border:1px solid #e2e8f0;">
                                    <tr>
                                        <td style="text-align:center;">
                                            <p style="color:#718096; font-size:13px; margin:0 0 5px 0; text-transform:uppercase; letter-spacing:1px;">Puntaje obtenido</p>
                                            <p style="color:#1a365d; font-size:32px; font-weight:700; margin:0;">{puntaje}/10</p>
                                        </td>
                                    </tr>
                                </table>
                            </td>
                        </tr>
                        <!-- Datos -->
                        <tr>
                            <td style="padding:0 30px 30px 30px;">
                                <table width="100%" cellpadding="0" cellspacing="0" style="background-color:#f8fafc; border-radius:10px; padding:20px; border:1px solid #e2e8f0;">
                                    <tr>
                                        <td>
                                            <p style="color:#1a365d; font-size:14px; font-weight:600; margin:0 0 10px 0;">Datos de su evaluación:</p>
                                            <p style="color:#4a5568; font-size:14px; margin:5px 0;"><strong>Nombre:</strong> {nombre}</p>
                                            <p style="color:#4a5568; font-size:14px; margin:5px 0;"><strong>Puntaje:</strong> {puntaje} de 10</p>
                                            <p style="color:#4a5568; font-size:14px; margin:5px 0;"><strong>Recomendación:</strong> {recomendacion}</p>
                                        </td>
                                    </tr>
                                </table>
                            </td>
                        </tr>
                        <!-- CTA -->
                        <tr>
                            <td style="padding:0 30px 30px 30px; text-align:center;">
                                <p style="color:#718096; font-size:14px; margin:0 0 15px 0;">¿Tiene preguntas? Contáctanos</p>
                                <a href="mailto:{EMAIL_USER}" style="display:inline-block; background:linear-gradient(135deg,#1a365d 0%,#2c5282 100%); color:#ffffff; text-decoration:none; padding:12px 30px; border-radius:8px; font-size:16px; font-weight:600;">Contactar al Bufete</a>
                            </td>
                        </tr>
                        <!-- Footer -->
                        <tr>
                            <td style="background-color:#f1f5f9; padding:20px 30px; text-align:center;">
                                <p style="color:#718096; font-size:12px; margin:0;">Este es un mensaje automático generado por nuestro sistema de evaluación.</p>
                            </td>
                        </tr>
                    </table>
                </td>
            </tr>
        </table>
    </body>
    </html>
    '''

    return asunto, html


def guardar_en_excel(nombre, celular, correo, puntaje, recomendacion):
    os.makedirs(DATA_DIR, exist_ok=True)

    if os.path.exists(EXCEL_FILE):
        wb = load_workbook(EXCEL_FILE)
        ws = wb.active
    else:
        wb = Workbook()
        ws = wb.active
        ws.title = 'Evaluaciones'
        ws.append(['Fecha', 'Nombre', 'Celular', 'Correo', 'Puntaje', 'Recomendación'])

    fecha = datetime.now().strftime('%Y-%m-%d %H:%M:%S')
    ws.append([fecha, nombre, celular, correo, puntaje, recomendacion])

    wb.save(EXCEL_FILE)


def enviar_email(nombre, puntaje, recomendacion, correo_destino):
    if not all([EMAIL_USER, EMAIL_PASS]):
        print('⚠️  Variables de entorno de email no configuradas. Se omite envío.')
        return False

    try:
        asunto, html = get_mensaje_email(nombre, puntaje, recomendacion)

        msg = MIMEMultipart()
        msg['From'] = EMAIL_USER
        msg['To'] = correo_destino
        msg['Subject'] = asunto
        msg.attach(MIMEText(html, 'html', 'utf-8'))

        with smtplib.SMTP_SSL('smtp.gmail.com', 465) as server:
            server.login(EMAIL_USER, EMAIL_PASS)
            server.sendmail(EMAIL_USER, correo_destino, msg.as_string())

        print(f'📧 Email enviado exitosamente a {correo_destino}')
        return True

    except Exception as e:
        print(f'❌ Error al enviar email: {e}')
        return False


@app.route('/evaluar', methods=['POST'])
def evaluar():
    try:
        data = request.get_json()

        nombre = data.get('nombre', '').strip()
        celular = data.get('celular', '').strip()
        correo = data.get('correo', '').strip()
        puntaje = data.get('puntaje', 0)

        if not all([nombre, celular, correo]):
            return jsonify({'success': False, 'message': 'Faltan datos de contacto'}), 400

        if not isinstance(puntaje, int) or puntaje < 0 or puntaje > 10:
            return jsonify({'success': False, 'message': 'Puntaje inválido'}), 400

        recomendacion = get_recomendacion(puntaje)

        guardar_en_excel(nombre, celular, correo, puntaje, recomendacion)

        enviar_email(nombre, puntaje, recomendacion, correo)

        return jsonify({
            'success': True,
            'recomendacion': recomendacion,
            'puntaje': puntaje,
            'message': 'Evaluación procesada correctamente'
        })

    except Exception as e:
        return jsonify({'success': False, 'message': str(e)}), 500


@app.route('/')
def index():
    return app.send_static_file('index.html')


@app.route('/health', methods=['GET'])
def health():
    return jsonify({'status': 'ok', 'timestamp': datetime.now().isoformat()})


if __name__ == '__main__':
    print('🚀 Iniciando servidor de evaluación...')
    print(f'📊 Archivo Excel: {EXCEL_FILE}')
    print(f'📧 Email configurado: {"Sí" if EMAIL_USER else "No (configure .env)"}')
    app.run(debug=True, port=5000)
