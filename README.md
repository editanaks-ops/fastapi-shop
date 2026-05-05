# 🛒 FastAPI Интернет-магазин 

Проект выполнен в рамках темы: **FastAPI — интернет-магазин**.

---

##  Цель

Разработка backend-приложения интернет-магазина с использованием FastAPI, базы данных и административной панели.

---

##  Реализованный функционал

###  Основная часть 

- Создано FastAPI-приложение
- Подключена база данных SQLite
- Реализованы CRUD-операции для товаров:
  - добавление
  - редактирование
  - удаление
- Реализована валидация входных данных (Pydantic)
  - при невалидных данных возвращается `422 Validation Error`
- Реализована навигация между страницами
- Используются шаблоны Jinja2

---

###  Дополнительно

- Реализована регистрация пользователей
- Реализована авторизация через JWT
- Настроена защита маршрутов
  - для неавторизованных пользователей: `401 Unauthorized`
  - для пользователей без прав: `403 Forbidden`
- Реализована корзина товаров (через cookies)
- Реализован подсчёт количества товаров
- Реализован подсчёт общей стоимости

---

##  Технологии

- FastAPI
- SQLAlchemy
- SQLite
- Jinja2
- JWT (python-jose)
- Cookies

---

##  Установка и запуск

```bash
git clone https://github.com/ТВОЙ_НИК/self_shop.git
cd self_shop
python -m venv .venv
source .venv/bin/activate   # Windows: .venv\Scripts\activate
pip install -r requirements.txt
uvicorn app.main:app --reloadОткрыть:

Открыть 

http://127.0.0.1:8000
http://127.0.0.1:8000/docs

Структура

app/
 ├── routes/
 ├── templates/
 ├── models.py
 ├── database.py
 ├── schemas.py
 └── main.py

requirements.txt
fastapi[all]
uvicorn[standard]
sqlalchemy
aiosqlite
passlib[bcrypt]
python-jose[cryptography]
jinja2
setuptools
wheel