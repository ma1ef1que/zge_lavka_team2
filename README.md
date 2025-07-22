
# Я.HR
Административная платформа - бот и веб админ-панель для управления пользователями и сообщениями, снижающая нагрузку на HR отдел.


## 📚 Оглавление

- [📌 Цели проекта](#цели-проекта)
- [🧑‍💼 Роли пользователей](#роли-пользователей)
- [📦 Технологии](#технологии)
  - [🧠 Backend](#backend)
  - [🤖 Telegram-бот](#telegram-бот)
  - [🔐 Безопасность и аутентификация](#безопасность-и-аутентификация)
  - [🖥️ Админ-панель](#админ-панель)
  - [💾 Хранение и кэш](#хранение-и-кэш)
- [🧪 Разработка и инструменты](#разработка-и-инструменты)
- [🚀 Запуск проекта](#запуск-проекта-для-разработки-со-стилизатором-ruff)
  - [⚙️ Ruff и стилистика](#стилистика)
  - [🐳 PostgreSQL и Redis в Docker](#инструкция-по-запуску-postgresql-и-redis-в-docker)
  - [🧬 Миграции](#миграции)
  - [🧪 Аудит и зависимости](#проверка-уязвимостей)
- [🖥️ Запуск Docker Compose локально](#запуск-локально-docker-compose)
- [🖥️ Деплой через Docker Compose](#деплой-docker-compos)
- [⚙️ CI/CD GitHub Actions](#настройка-cicd-через-action-github)
---

## Цели проекта

- 📥 Быстрый доступ к HR-информации через Telegram-бота
- ⚙️ Управление контентом и пользователями через Web-интерфейс
- 🌐 Поддержка WebApps в Telegram для запуска админки прямо в боте
- 👥 Роли: **Пользователь**, **HR-менеджер**, **Администратор**

---
## Роли пользователей

| Роль      | Возможности                                                   |
|-----------|---------------------------------------------------------------|
| `user`    | Получает информацию от бота                                   |
| `manager` | Управляет сообщениями                                         |
| `admin`   | Управляет пользователями, сообщениями, ролями, настройками    |
---

## Технологии
![Python 3.11](https://img.shields.io/badge/Python-3.11-3776AB?logo=python&logoColor=white)

### Backend


| Технология | Назначение |
|------------|------------|
| ![FastAPI](https://img.shields.io/badge/FastAPI-0.115.14-009688?logo=fastapi&logoColor=white) | Backend фреймворк |
| ![SQLAlchemy](https://img.shields.io/badge/SQLAlchemy-2.0.41-1C1C1C?logo=sqlalchemy&logoColor=white) | ORM |
| ![asyncpg](https://img.shields.io/badge/asyncpg-0.30.0-4169E1?logo=postgresql&logoColor=white) | PostgreSQL драйвер |
| ![Alembic](https://img.shields.io/badge/Alembic-1.16.2-000000?logo=alembic&logoColor=white) | Миграции |
| ![Pydantic](https://img.shields.io/badge/Pydantic_Settings-2.10.1-E92063?logo=pydantic&logoColor=white) | Конфигурации |

### Telegram-бот

| Технология | Назначение |
|------------|------------|
| ![Aiogram](https://img.shields.io/badge/Aiogram-3.20.0-2CA5E0?logo=telegram&logoColor=white) | Асинхронный Telegram-бот |
| ![WebApps](https://img.shields.io/badge/Telegram_WebApps-26A5E4?logo=telegram&logoColor=white) | Встраиваемая админка |

### Безопасность и аутентификация

| Технология | Назначение |
|------------|------------|
| ![Passlib](https://img.shields.io/badge/Passlib+bcrypt-1.7.4-FF6B6B?logo=keycdn&logoColor=white) | Хеширование паролей |
| ![JWT](https://img.shields.io/badge/PyJWT-2.10.1-000000?logo=jsonwebtokens&logoColor=white) | Аутентификация |

### Админ-панель

| Технология | Назначение |
|------------|------------|
| ![SQLAdmin](https://img.shields.io/badge/SQLAdmin-0.20.1-4479A1?logo=sqlite&logoColor=white) | UI для админки |

### Хранение и кэш

| Технология | Назначение |
|------------|------------|
| ![Redis](https://img.shields.io/badge/Redis-6.2-DC382D?logo=redis&logoColor=white) | Кэш и сессии |
| ![Storages](https://img.shields.io/badge/FastAPI_Storages-0.3.0-009688?logo=fastapi&logoColor=white) | Хранение файлов |

---

## Разработка и инструменты

- Uvicorn — ASGI сервер
- Ruff — линтер и автоформаттер
- Pre-commit — хуки
- Pip-audit — проверка уязвимостей
- Pip-chill — заморозка зависимостей

---


## Запуск проекта для разработки со стилизатором Ruff

### Основное

1. Базовая версия Python - 3.11.
2. В файле `requirements_style.txt` находятся зависимости для стилистики.
3. В каталоге `src` находится базовая структура проекта
4. В файле `src/requirements.txt` прописываются базовые зависимости.
5. В каталоге `infra` находятся настроечные файлы проекта. Здесь же размещать файлы для docker compose.

### Стилистика

Для стилизации кода используется пакеты `Ruff` и `Pre-commit`

Проверка стилистики кода осуществляется командой
```shell
ruff check
```

Если одновременно надо пофиксить то, что можно поиксить автоматически, то добавляем параметр `--fix`
```shell
ruff check --fix
```

Что бы стилистика автоматически проверялась и поправлялась при комитах надо добавить hook pre-commit к git

```shell
pre-commit install
```


### Инструкция по запуску PostgreSQL и Redis в Docker

1. **Настройка переменных окружения**
   - Перейдите в директорию `infra/`
   - Создайте файл `.env` на основе примера:
     ```bash
     cp .env.example .env
     ```
   - Отредактируйте `.env`, указав свои настройки (логин, пароль, имя БД, токен)
   - Создайте в `.env` JWT_SECRET_KEY для верификации jwt токена:
    ```bash
    echo "JWT_SECRET_KEY=$(python -c 'import secrets; print(secrets.token_urlsafe(32))')" >> .env
    ```

2. **Запуск базы данных**
   - Выполните команду:
     ```bash
     docker compose -f docker-compose.yml up -d
     ```
   - Проверить работу контейнера:
     ```bash
     docker ps
     ```

3. **Работа с базой данных**
   - Для управления таблицами используйте любой DB-Viewer (DBeaver, TablePlus, pgAdmin)
   - Параметры подключения:
     - Хост: `localhost`
     - Порт: `5432`
     - Данные для входа возьмите из файла `.env`

4. **Остановка базы данных**
   ```bash
   docker compose -f docker-compose.yml down
   ```

При возникновении проблем:
- Проверьте, что порт 5432 не занят
- Убедитесь, что значения в `.env` корректны
- Проверьте логи контейнера: `docker logs <имя_контейнера>`


### Проверка уязвимостей

```bash
pip-audit -r src/requirements.txt
```

Пример успешного результата:

```bash
No known vulnerabilities found
```

Если есть уязвимости, инструмент предложит обновить версии пакетов.

### Генерация компактного requirements.txt

```
pip-chill > src/requirements.txt
```

### Запуск приложений
**FastAPI (веб-админка)**

```
python -m uvicorn src.api.run_fastapi:app --reload
```

**Telegram бот**
```
python -m src.bot.main
```

### Миграции
**Создание новой миграции**

```
alembic revision --autogenerate -m "описание изменений"
```
**Применение миграций**

```
alembic upgrade head
```
**Откат миграции**

```
alembic downgrade -1
```


## Запуск локально Docker Compose
Для проверки работоспособности проекта перед отправкой на удалённый сервер реализован локальный запуск
- для этого перейдите в директорию ```infra/```
- заполните ```.env.pre-production``` по образцу ```.env.pre-production.example```
- Выполните команду: 
```bash
docker compose -f docker-compose.pre-production.yml up -d
```
Для остановки
```bash
docker compose -f docker-compose.pre-production.yml down
```
## Деплой Docker-Compos
Для сборки собственных образов необходимо иметь аккаунт на https://hub.docker.com/
Сборка собственных образов и отправка на `dockerhub`.
Из корневой директории проекта необходимо выполнить команды:
```bash
docker build -f infra/backend.Dockerfile -t you_docker_name/hr-backend:latest .
docker push you_docker_name/hr-backend:latest

docker build -f infra/bot.Dockerfile -t you_docker_name/hr-bot:latest .
docker push you_docker_name/hr-bot:latest

docker build -f infra/gateway.Dockerfile -t you_docker_name/hr-gateway:latest .
docker push you_docker_name/hr-gateway:latest
```

Измените названия образов на собственные в `docker-compose.production.yml` и можно его отправить на ваш удалённый сервер любым удобным образом. В директории с `docker-compose.production.yml` необходимо создать `.env.production` по образцу `infra/.env.production`

## Настройка CI/CD через Action GitHub

Необходимо в репозитории проекта перейти

` Settings -> Security -> Secrets and variable -> Actions -> Secrets`
и создать Secrets
```bash
POSTGRES_USER                   # имя пользователя PostgreSQL
POSTGRES_PASSWORD               # пароль пользователя
POSTGRES_DB                     # название базы данных
POSTGRES_SERVER                 # хост БД
POSTGRES_PORT                   # порт PostgreSQL
REDIS_SERVER                    # хост Redis
DOMAIN_NAME                     # ваш домен (например `https://example.com`)
BOT_NAME                        # имя бота
BOT_TOKEN                       # токен от @BotFather
ADMIN_NAME                      # логин админа
ADMIN_PASSWORD                  # пароль админа
ADMIN_TELEGRAM_ID               # ваш ID в Telegram
TEST                            # режим тестирования (`1` или `0`)
JWT_ALGORITHM                   # алгоритм подписи
JWT_ACCESS_TOKEN_EXPIRE_MINUTES # срок жизни токена
JWT_SECRET_KEY                  # секретный ключ (сгенерируйте случайную строку)
DOCKERHUB_USERNAME              # логин в DockerHub
DOCKERHUB_PASSWORD              # токен для DockerHub
```

### CI/CD триггеры

**Запуск деплоя**

- При любом push в ветку `develop`
- При закрытии (merge/close) Pull Request в ветки `develop` и `main`

**Не запускается при**

- Прямых push в `main` (деплой в main только через PR)
- Push и PR в другие ветки, кроме `develop` и `main`
- Открытии и редактировании PR (только закрытие)
