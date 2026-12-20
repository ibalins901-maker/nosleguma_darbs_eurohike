# EuroHike – tehniskais apraksts

## 1. Projekta mērķis

EuroHike ir Eiropas pārgājienu taku un kalnu virsotņu katalogs, kas ļauj lietotājiem meklēt, filtrēt un salīdzināt objektus. Informācija ir pieejama gan tīmekļa lietotnē, gan Claude mākslīgā intelekta asistentā, izmantojot MCP serveri.

## 2. Izmantotās tehnoloģijas

| Tehnoloģija | Pielietojums |
|---|---|
| Python 3.12 | Programmatūras izstrāde |
| Flask | Tīmekļa lietotne |
| HTML un CSS | Lietotāja saskarne |
| PostgreSQL | Datu glabāšana |
| Psycopg | Savienojums ar datubāzi |
| FastMCP | MCP servera izstrāde |
| Gunicorn | Tīmekļa servera palaišana mākoņvidē |
| Flask-WTF | CSRF aizsardzība |
| Git un GitHub | Versiju kontrole |
| Render | Publicēšana mākoņvidē |
| Claude | MCP integrācijas izmantošana un testēšana |
| ChatGPT | Izstrādes palīgs |

## 3. Sistēmas arhitektūra

Sistēmu veido trīs galvenās komponentes:

- Flask tīmekļa lietotne.
- FastMCP serveris.
- PostgreSQL datubāze.

Tīmekļa lietotne nodrošina datu apskatīšanu, meklēšanu, filtrēšanu, pievienošanu un rediģēšanu. MCP serveris nodrošina Claude piekļuvi datu lasīšanas funkcijām.

Abas komponentes izmanto vienu PostgreSQL datubāzi. Tādējādi tīmekļa lietotnē veiktās datu izmaiņas ir pieejamas arī Claude.

## 4. Datubāzes struktūra

Datubāzē ir divas savstarpēji saistītas tabulas.

### countries

| Lauks | Datu tips | Apraksts |
|---|---|---|
| id | INTEGER | Primārā atslēga |
| name | VARCHAR(100) | Valsts nosaukums |
| region | VARCHAR(100) | Eiropas reģions |

### locations

| Lauks | Datu tips | Apraksts |
|---|---|---|
| id | INTEGER | Primārā atslēga |
| country_id | INTEGER | Ārējā atslēga uz countries |
| name | VARCHAR(150) | Objekta nosaukums |
| type | VARCHAR(20) | Pārgājienu taka vai virsotne |
| mountain_range | VARCHAR(100) | Kalnu grēda |
| nearest_town | VARCHAR(100) | Tuvākā vai ceļotājam piemērotā pilsēta |
| elevation_m | INTEGER | Augstums metros |
| distance_km | NUMERIC(6,2) | Attālums kilometros |
| difficulty | VARCHAR(20) | Grūtības pakāpe |
| description | TEXT | Objekta apraksts |
| source_url | TEXT | Informācijas avots |

Starp tabulām pastāv viens pret daudziem (1:N) saistība. Vienai valstij var būt vairāki objekti.

Sākotnējā datubāzē ir 5 valstis un 20 objekti. Testēšanas laikā mākoņdatubāze tika papildināta ar Spāniju un Montserrata objektu.

## 5. Tīmekļa lietotnes funkcionalitāte

Lietotne nodrošina:

- Objektu sarakstu ar meklēšanu un filtrēšanu.
- Objekta detalizēto skatu.
- Jaunu objektu pievienošanu.
- Esošo objektu rediģēšanu.
- Jaunu valstu pievienošanu.
- Administratora autentifikāciju.
- Servera puses datu validāciju.

## 6. MCP rīki

| Rīks | Parametri | Pielietojums |
|---|---|---|
| find_locations | country, location_type, search | Objektu meklēšana un filtrēšana |
| get_location_details | name, country | Detalizētas informācijas iegūšana |
| highest_peaks | limit, country | Augstāko virsotņu atlase |

Visi trīs MCP rīki izmanto SELECT vaicājumus un neveic datu izmaiņas.

Ja objekts nav atrasts, serveris atgriež saprotamu paziņojumu un tukšu rezultātu.

## 7. Drošība un datu validācija

Datu pievienošanas un rediģēšanas funkcijas ir aizsargātas ar administratora autentifikāciju.

SQL vaicājumos tiek izmantoti parametri, lai samazinātu SQL injekciju risku. Datu ievades formas ir aizsargātas pret CSRF uzbrukumiem.

Servera pusē tiek pārbaudīti obligātie lauki, skaitliskās vērtības, objektu veidi un dublikāti.

Piekļuves dati un slepenās atslēgas tiek glabātas vides mainīgajos. Lokālais .env fails ir iekļauts .gitignore.

## 8. Lokālā palaišana

Nepieciešams Python un PostgreSQL.

1. Izveido Python virtuālo vidi.
2. Instalē bibliotēkas no requirements.txt.
3. Izveido PostgreSQL datubāzi.
4. Izpildi database/schema.sql un database/seed.sql.
5. Konfigurē .env failu, izmantojot .env.example paraugu.
6. Palaid tīmekļa lietotni ar komandu `python app.py`.
7. Atsevišķā terminālī palaid MCP serveri ar komandu `python mcp_server.py`.

Lokālā tīmekļa adrese: http://127.0.0.1:5000

Lokālā MCP adrese: http://127.0.0.1:8000/mcp

## 9. Publicēšana

Render vidē ir izveidota PostgreSQL datubāze un divi tīmekļa pakalpojumi.

Tīmekļa lietotnes palaišanas komanda: `gunicorn app:app`.

MCP servera palaišanas komanda: `python mcp_server.py`.

Abi pakalpojumi izmanto vienas mākoņdatubāzes Internal Database URL.

MCP servera publiskā adrese:

https://nosleguma-darbs-eurohike.onrender.com

https://nosleguma-darbs-eurohike-1.onrender.com/mcp

GitHub repozitorijs:

https://github.com/ibalins901-maker/nosleguma_darbs_eurohike

## 10. Testēšana

Veikta lokālā un mākoņvides funkcionalitātes testēšana, datu validācijas pārbaude un datu saglabāšanās pārbaude pēc tīmekļa servera restartēšanas.

Pārbaudīti visi trīs MCP rīki un veikti pieci Claude integrācijas testi.

Testēšanas ekrānuzņēmumi atrodas mapē docs/ekranuznemumi.

## 11. Sistēmas ierobežojumi

- Katalogā nav iekļautas visas Eiropas pārgājienu takas un virsotnes.
- Dati netiek automātiski atjaunināti no ārējiem avotiem.
- Nav karšu, GPS navigācijas un maršrutu plānošanas.
- MCP lasīšanas funkcijas ir publiski pieejamas bez autentifikācijas.
- Render bezmaksas pakalpojumiem iespējama aizkavēta palaišana un resursu ierobežojumi.

### Statiskā koda drošības analīze

Programmatūras drošības pārbaudei izmantots Bandit rīks. Pārbaudīta 521 Python koda rinda četros failos.

Sākotnējā pārbaudē konstatēta viena augsta riska problēma (B201), kas saistīta ar Flask debug režīmu. Problēma novērsta, atspējojot debug režīmu.

Atkārtotajā pārbaudē Bandit nekonstatēja nevienu drošības problēmu.

Pārbaudes rezultāti saglabāti failā `docs/bandit_atskaite.html`.

Bandit pārbaude neaizstāj pilnvērtīgu sistēmas drošības auditu.
