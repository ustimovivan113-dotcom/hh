# HH.ru + PostgreSQL: Сбор вакансий и анализ

Проект получает данные о компаниях и вакансиях с **hh.ru**, сохраняет в **PostgreSQL**, предоставляет аналитику через `DBManager`.

## Функции
- Получение данных через API hh.ru
- Автоматическое создание БД и таблиц
- Загрузка 10+ компаний и их вакансий
- 5 SQL-запросов: компании, вакансии, средняя з/п, выше средней, по ключевому слову

## Технологии
- Python 3.13
- Poetry
- requests
- psycopg2
- PostgreSQL

## Установка

```bash
git clone https://github.com/ТВОЙ_ЛОГИН/hh-vacancies-db.git
cd hh-vacancies-db
poetry install