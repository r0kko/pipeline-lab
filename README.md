# Pipeline Lab

Приложение Flask возвращает имя сервиса и версию на `/`, а на `/health` отвечает `{"status":"ok"}`.

## Локальная проверка

Запустим команды из корня проекта с Python 3.12.

```bash
python3.12 -m venv venv
. venv/bin/activate
python -m pip install -r app/requirements-dev.txt
ruff check app
pytest app/tests -v
python -m flask --app app/app.py run --host 127.0.0.1 --port 8000
```

Во втором терминале проверим оба адреса.

```bash
curl -fsS http://127.0.0.1:8000/health
curl -fsS http://127.0.0.1:8000/
```

Если переменная `APP_VERSION` не задана, приложение вернёт версию `dev`.
