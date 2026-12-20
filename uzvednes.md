# MI uzvedņu žurnāls

## Projekts

EuroHike – Eiropas pārgājienu taku un kalnu virsotņu katalogs.

## Izmantotais MI rīks

ChatGPT

## 1. posms – Tēmas izvēle un projekta sagatavošana

Datums: 20.12.2026.

### Uzvedne Nr. 1

 Tu esi pasniedzējs un labi orientējis (MI, API, kodēšanā, GIT, GITHUB, VS CODE, MCP un citos izstrādei nepieciešamajos rīkos. Man ir nepieciešams sagatavot noslēguma darbu kursā " programmatūras izstrāde ar MI". Šoreiz vēlos vienkāršāko un drošu variantu, lai varu nodot un aizstāvēt 22/12. Iesaki vienkāršako tēmu, lai dati būtu pieejami publiski, vēlams par ceļošanu, vai no piedāvātājām tēmās. Pievienoju PDF ar nosacījumiem, uzdevumiem, prasībām u.c. Uzdod jautājumus ja nepieciešams.


### Rezultāts

Izvēlēta tēma EuroHike. Plānots izmantot divas
saistītas datubāzes tabulas, trīs tīmekļa lapas
skatus un trīs MCP rīkus.

### Mans lēmums

Izvēlējos vienkāršotu risinājumu bez interaktīvām
kartēm, GPS navigācijas un ārējo API integrācijām,
lai samazinātu izstrādes sarežģītību.

### Kļūdu žurnāls

1 MI piedāvāja valstu tabulā iekļaut galvaspilsētu, kas nav tieši saistīta ar pārgājiena atrašanās vietu.Konstatēju, ka ceļotājam svarīgāka ir objektam tuvākā pilsēta. Izņēmu lauku capital un objektu tabulā pievienoju nearest_town.
2 MI sākotnēji neparedzēja aizsardzību pret virsotņu dublēšanos. Pārskatot SQL kodu, konstatēts, ka atkārtota seed.sql izpilde radītu dublikātus. Pievienots UNIQUE nosacījums un ON CONFLICT DO NOTHING. 
3  MI ģenerētā validācija ļāva pievienot kalnu virsotni bez augstuma un pārgājienu taku bez distances.
4 MI nepārbaudīja, vai atjauninātais bibliotēku saraksts ir augšupielādēts GitHub. Render publicēšanas laikā parādījās ModuleNotFoundError.
5 	MI ģenerētajā Flask kodā bija atstāts debug=True. Bandit identificēja B201 augsta riska drošības problēmu.



Dokumenta sākumā pievieno piezīmi: Uzvednes apkopotas un strukturētas pa izstrādes posmiem, vietām precizējot to formulējumu.

## 1. Projekta tēmas izvēle un plānošana

- Vai noslēguma darbam varētu izveidot Eiropas pārgājienu taku un kalnu virsotņu katalogu?
- Izveido projekta izstrādes plānu pa soļiem. Vēlos pats veikt darbības VS Code un saprast izstrādāto kodu.

## 2. Datubāzes izstrāde

- Sagatavo PostgreSQL datubāzes struktūru ar divām savstarpēji saistītām tabulām – countries un locations.
- Valsts galvaspilsētas vietā vēlos norādīt pārgājiena takai vai kalnu virsotnei tuvāko pilsētu.
- Sagatavo sākotnējos datus piecām Eiropas valstīm, desmit pārgājienu takām un desmit kalnu virsotnēm.
- Kā nodrošināt, lai atkārtota seed.sql faila izpilde neveidotu dublikātus?
- Kādēļ PostgreSQL terminālī latviešu valodas burti netiek attēloti korekti?

## 3. Tīmekļa lietotnes izstrāde

- Izveido Flask tīmekļa lietotnes sākumlapu, kurā iespējams meklēt objektus pēc nosaukuma un filtrēt pēc valsts un objekta veida.
- Izveido detalizēto objekta skatu, kurā redzams augstums, distance, grūtības pakāpe, apraksts un informācijas avots.
- Papildini lietotni ar iespēju pievienot jaunas valstis, pārgājienu takas un kalnu virsotnes, kā arī rediģēt esošos objektus.
- Kā nodrošināt, lai kalnu virsotni nevarētu pievienot bez augstuma un pārgājienu taku bez distances?
- Kā pārbaudīt servera puses validāciju, ja pārlūkprogramma neļauj ievadīt negatīvu vērtību?

## 4. MCP servera izstrāde

- Izveido FastMCP serveri, kas izmanto to pašu PostgreSQL datubāzi, kuru izmanto Flask lietotne.
- Izveido trīs MCP rīkus: find_locations, get_location_details un highest_peaks. Rīkiem jānodrošina tikai datu lasīšana.
- Papildini MCP rīkus ar aprakstiem latviešu valodā un saprotamu paziņojumu gadījumā, ja objekts nav atrasts.
- Sagatavo test_mcp.py failu, lai varētu pārbaudīt visu trīs MCP rīku darbību pirms savienošanas ar Claude.

## 5. Drošība

- Kā nodrošināt, lai publiski pieejamajā tīmekļa lietotnē tikai administrators varētu pievienot un rediģēt datus?
- Kā konfigurēt administratora lietotājvārdu, paroli un SECRET_KEY, neglabājot tos programmatūras kodā?
- Kā ieviest CSRF aizsardzību Flask datu ievades formās?
- Kā pārbaudīt, vai .env fails nav augšupielādēts GitHub un nav atrodams Git vēsturē?

## 6. Publicēšana Render vidē

- Palīdzi soli pa solim izveidot PostgreSQL datubāzi Render vidē un importēt schema.sql un seed.sql failus.
- Kā konfigurēt DATABASE_URL, lai Flask lietotne un MCP serveris izmantotu vienu mākoņdatubāzi?
- Render publicēšanas laikā saņemu kļūdu ModuleNotFoundError: No module named 'flask_wtf'. Kā to novērst?
- Pēc lietotnes publicēšanas saņemu HTTP 500 kļūdu. Kā pārbaudīt datubāzes savienojumu?
- MCP servera publicēšanas laikā saņemu KeyError: 'SECRET_KEY'. Kā pārbaudīt servera palaišanas konfigurāciju?
- Kā pārbaudīt, vai PostgreSQL datubāzē ievadītie dati saglabājas pēc tīmekļa servera restartēšanas?

## 7. Claude integrācija un testēšana

- Kā pievienot publicēto MCP serveri Claude bezmaksas versijā?
- Kā pārbaudīt, vai Claude izmanto EuroHike MCP rīkus, nevis savas vispārīgās zināšanas?
- Kā pārbaudīt, vai tīmekļa lietotnē veiktās datu izmaiņas ir pieejamas arī Claude?
- Kā saglabāt testēšanas ekrānuzņēmumus PNG formātā projekta dokumentācijas mapē?

### Claude testēšanā izmantotie jautājumi

1. Kādas pārgājienu takas ir Polijā?
2. Kāda informācija ir pieejama par Rysy virsotni EuroHike katalogā?
3. Kuras ir trīs augstākās kalnu virsotnes EuroHike katalogā?
4. Kādas pārgājienu takas ir Polijā? Atkārtoti izmanto EuroHike MCP rīku find_locations, lai iegūtu aktuālos datus no datubāzes.
5. Kāda informācija par Everesta virsotni ir pieejama EuroHike katalogā? Izmanto tikai EuroHike datus.

## 8. Dokumentācijas sagatavošana

- Sagatavo TEHNISKAIS_APRAKSTS.md dokumentu, iekļaujot sistēmas arhitektūru, datubāzes struktūru, MCP rīkus, drošību, palaišanas instrukcijas un ierobežojumus.
- Sagatavo LIETOTAJA_PAMACIBA.md dokumentu ar tīmekļa lietotnes izmantošanas instrukcijām un Claude savienošanas soļiem.
- Papildini README.md ar publiskajām adresēm, projekta funkcionalitāti, izmantotajām tehnoloģijām un lokālās palaišanas instrukcijām.

## 9. MI izmantošanas secinājumi

MI izmantoju kā programmēšanas un problēmu risināšanas palīgu visos projekta izstrādes posmos. Pats izpildīju termināļa komandas, konfigurēju datubāzi, publicēju lietotni, veicu funkcionālos testus un saglabāju izmaiņas GitHub.

Izstrādes laikā pārliecinājos, ka MI ģenerētais kods ir jāpārbauda praktiski. Vairākas problēmas tika konstatētas tikai testēšanas un publicēšanas laikā.

MI palīdzēja paātrināt izstrādi, tomēr man pašam bija jāsaprot piedāvātie risinājumi, jāanalizē kļūdu paziņojumi un jāpieņem gala lēmumi.