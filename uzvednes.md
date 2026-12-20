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

### Kļūdu žirnāls

1 MI piedāvāja valstu tabulā iekļaut galvaspilsētu, kas nav tieši saistīta ar pārgājiena atrašanās vietu.Konstatēju, ka ceļotājam svarīgāka ir objektam tuvākā pilsēta. Izņēmu lauku capital un objektu tabulā pievienoju nearest_town.
2 MI sākotnēji neparedzēja aizsardzību pret virsotņu dublēšanos. Pārskatot SQL kodu, konstatēts, ka atkārtota seed.sql izpilde radītu dublikātus. Pievienots UNIQUE nosacījums un ON CONFLICT DO NOTHING. 
3  MI ģenerētā validācija ļāva pievienot kalnu virsotni bez augstuma un pārgājienu taku bez distances.