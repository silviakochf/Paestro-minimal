"""
Integração com o Google Drive via Google Apps Script (web app).

Substitui a Service Account / Drive API. O Flask envia o arquivo em base64
para o script (apps_script/Code.gs), que grava na pasta do Drive.
"""
import base64
import logging
import os

import requests
from flask import current_app, jsonify

logger = logging.getLogger(__name__)

XLSX_MIME = 'application/vnd.openxmlformats-officedocument.spreadsheetml.sheet'
TIMEOUT = 90


def _cfg(key, default=''):
    return current_app.config.get(key) or os.environ.get(key, default)


def drive_enabled():
    return bool(_cfg('APPS_SCRIPT_URL'))


def upload_excel_to_drive(excel_data, file_name, folder_id=None, escola=None):
    """
    Envia o Excel ao Apps Script. Retorna o id do arquivo no Drive ou None.
    O script atual exige folderId (fileName, folderId, fileData em base64).
    """
    url = _cfg('APPS_SCRIPT_URL')
    if not url:
        logger.error('APPS_SCRIPT_URL não configurada.')
        return None

    if not folder_id:
        logger.error('folderId ausente: o script atual não cria pastas.')
        return None

    # Campos do script existente: fileName, folderId, fileData.
    payload = {
        'fileName': file_name,
        'folderId': folder_id,
        'fileData': base64.b64encode(excel_data).decode('ascii'),
    }

    try:
        # O Apps Script responde com um 302 para script.googleusercontent.com;
        # o requests segue o redirect e recebe o JSON final.
        resp = requests.post(
            url,
            json=payload,  # o doPost lê o corpo em e.postData.contents
            timeout=TIMEOUT,
            allow_redirects=True,
        )
    except requests.RequestException as e:
        logger.error(f'Falha de rede ao chamar o Apps Script: {e}')
        return None

    ctype = resp.headers.get('Content-Type', '')
    if 'json' not in ctype and not resp.text.lstrip().startswith('{'):
        # HTML = implantação sem acesso "Qualquer pessoa" ou erro do script
        logger.error(f'Apps Script devolveu HTML (status {resp.status_code}): {resp.text[:200]}')
        return None

    try:
        result = resp.json()
    except ValueError:
        logger.error(f'Resposta inválida do Apps Script: {resp.text[:200]}')
        return None

    if not result.get('success'):
        logger.error(f"Apps Script recusou o upload: {result.get('error')}")
        return None

    return result.get('fileId') or 'ok'


def get_drive_folders():
    """Lista as pastas disponíveis (FOLDER_MAP da configuração)."""
    folder_map = current_app.config.get('FOLDER_MAP', {})
    folders = [{'id': v, 'name': k} for k, v in sorted(folder_map.items())]
    return jsonify({'success': True, 'folders': folders})
