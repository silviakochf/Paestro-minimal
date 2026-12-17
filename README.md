# Paestro

Sistema de gestão e Busca Ativa educacional (dados do EducarWeb): chamada em visita, análise de frequência e relatórios consolidados.

## Google Drive via Apps Script (sem API/Service Account)

O app envia `{fileName, folderId, fileData(base64)}` por POST JSON para a URL `/exec` do seu script
(implantado como App da Web, acesso "Qualquer pessoa"). O `folderId` vem do `FOLDER_MAP` (`app/config.py`).
Configure `APPS_SCRIPT_URL` no `.env` ou no Render. Ao editar o script, crie uma nova versão da implantação.

## Rodar

```
pip install -r requirements.txt
cp .env.example .env   # preencha APP_PASSWORD e APPS_SCRIPT_URL
python run.py
```
Produção (Render): `gunicorn run:app`.
