# EuroHike

Eiropas pārgājienu taku un kalnu virsotņu katalogs ar MCP serveri.

## Projekta mērķis

Nodrošināt iespēju meklēt, filtrēt un salīdzināt Eiropas pārgājienu takas un kalnu virsotnes gan tīmekļa lietotnē, gan Claude mākslīgā intelekta asistentā.

## Publiskās adreses

- Tīmekļa lietotne: https://nosleguma-darbs-eurohike.onrender.com
- MCP serveris: https://nosleguma-darbs-eurohike-1.onrender.com/mcp

## Funkcionalitāte

- Objektu meklēšana un filtrēšana.
- Detalizēta objektu informācija.
- Jaunu valstu un objektu pievienošana.
- Objektu rediģēšana.
- Administratora autentifikācija.
- Servera puses datu validācija.
- Claude integrācija ar MCP serveri.

## Izmantotās tehnoloģijas

Python, Flask, HTML, CSS, PostgreSQL, Psycopg, FastMCP, Flask-WTF, Gunicorn, GitHub un Render.

## Lokālā uzstādīšana

Nepieciešams Python 3.12 un PostgreSQL.

### 1. Lejupielādē projektu

```bash
git clone https://github.com/ibalins901-maker/nosleguma_darbs_eurohike.git
cd nosleguma_darbs_eurohike
```

### 2. Izveido virtuālo vidi

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
```

### 3. Instalē bibliotēkas

```powershell
pip install -r requirements.txt
```

### 4. Sagatavo datubāzi

Izveido PostgreSQL datubāzi ar nosaukumu eurohike un izpildi SQL failus šādā secībā:

- database/schema.sql
- database/seed.sql

### 5. Konfigurē vides mainīgos

Izveido .env failu, izmantojot .env.example paraugu.

Norādi datubāzes savienojuma parametrus, administratora lietotājvārdu, paroli un SECRET_KEY.

### 6. Palaid tīmekļa lietotni

```powershell
python app.py
```

Atver http://127.0.0.1:5000

### 7. Palaid MCP serveri

Atsevišķā terminālī aktivizē virtuālo vidi un izpildi:

```powershell
python mcp_server.py
```

Lokālā MCP adrese: http://127.0.0.1:8000/mcp

## MCP rīki

| Rīks | Funkcija |
|---|---|
| find_locations | Objektu meklēšana un filtrēšana |
| get_location_details | Detalizētas informācijas iegūšana |
| highest_peaks | Augstāko virsotņu atlase |

Visi MCP rīki paredzēti tikai datu lasīšanai.

## Drošība

- Piekļuves dati tiek glabāti vides mainīgajos.
- SQL vaicājumos tiek izmantoti parametri.
- Datu rediģēšana ir pieejama tikai administratoram.
- Datu ievades formas ir aizsargātas pret CSRF uzbrukumiem.
- Tiek veikta servera puses datu validācija.

## Testēšana

Pārbaudīta tīmekļa lietotnes funkcionalitāte, datu validācija, datu saglabāšanās pēc servera restartēšanas un MCP integrācija ar Claude.

Veiksmīgi izpildīti pieci Claude integrācijas testi.

## Dokumentācija

- [Tehniskais apraksts](docs/TEHNISKAIS_APRAKSTS.md)
- [Lietotāja pamācība](docs/LIETOTAJA_PAMACIBA.md)
- [Testēšanas ekrānuzņēmumi](docs/ekranuznemumi)
- [MI uzvednes un kļūdu analīze](uzvednes.md)

## Ierobežojumi

EuroHike ir mācību projekts ar ierobežotu datu apjomu. Informācija netiek automātiski atjaunināta. Render bezmaksas pakalpojumiem iespējama aizkavēta palaišana.

## Autors

Ivars Bāliņš

Noslēguma darbs – MI programmatūras izstrādē, 2026.