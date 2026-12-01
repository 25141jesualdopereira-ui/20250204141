# Trabalho Final Programasaun Web

**Naran:** Jesualdo Silvestre Abel Pereira  
**NRE:** 20250204141

Portofoliu Django ho MySQL: perfil, edukasaun, abilidade, projetu, esperiensia, formulariu kontaktu no Django Admin.

## Rekizitu
Python 3.13, MySQL 8.4, internet ba instalasaun biblioteka. Windows CMD.

## Instalasaun
Download repository ZIP no extrai. Loke CMD iha pasta ne'ebe iha manage.py.

```cmd
py -3.13 -m venv venv
venv\Scripts\python.exe -m pip install -r requirements.txt
```

Kria database iha MySQL client/Workbench:

```sql
CREATE DATABASE db_portfolio CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci;
```

Konfigura koneksaun iha CMD ida-ne'e (troka ho konfigurasaun laptop rasik). Komandu set /p husu password; valor hatudu iha ekran durante hakerek.

```cmd
set PORTFOLIO_DB_HOST=127.0.0.1
set PORTFOLIO_DB_PORT=3306
set PORTFOLIO_DB_NAME=db_portfolio
set PORTFOLIO_DB_USER=root
set /p PORTFOLIO_DB_PASSWORD=Password MySQL: 
venv\Scripts\python.exe manage.py migrate
venv\Scripts\python.exe manage.py loaddata portfolio_demo
venv\Scripts\python.exe manage.py createsuperuser
venv\Scripts\python.exe manage.py runserver
```

Portofoliu: http://127.0.0.1:8000/  
Admin: http://127.0.0.1:8000/admin/

Kria username/password admin rasik ho createsuperuser. Kredensial orijinal, mensajen privadu no backup konta la inklui iha repository. Fixture inklui konteudu portofoliu no media ba demonstrasaun.

`.env.example` hatudu naran variavel; settings.py lee environment, la lee ficheiru .env automaticamente. Porta MySQL bele 3307 se instalasaun laptop uza porta ne'e.

## Verifikasaun
```cmd
venv\Scripts\python.exe manage.py check
```

Menu website: Home, About Me, Education, Skills, Projects, Experience, Contact. Mensajen kontaktu rai iha Admin > Contact messages. Rejistu bele aumenta/edita/hamoos iha Django Admin.

## Preview estatik online
https://25141jesualdopereira-ui.github.io/portfolio/

Preview estatik la hala'o Django/MySQL. Kode iha repository ida-ne'e mak aplikasaun Django kompletu. Konfigurasaun DEBUG ba demonstrasaun lokal; hosting publiku presiza konfigurasaun production.
