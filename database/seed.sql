-- Sākotnējie dati par valstīm
INSERT INTO countries (name, region)
VALUES
    ('Polija', 'Centrāleiropa'),
    ('Slovākija', 'Centrāleiropa'),
    ('Austrija', 'Centrāleiropa'),
    ('Vācija', 'Centrāleiropa'),
    ('Itālija', 'Dienvideiropa')
ON CONFLICT (name) DO NOTHING;

-- Sākotnējie dati par kalnu virsotnēm
INSERT INTO locations (
    country_id,
    name,
    type,
    mountain_range,
    nearest_town,
    elevation_m,
    description,
    source_url
)
VALUES (
    (SELECT id FROM countries WHERE name = 'Polija'),
    'Rysy',
    'peak',
    'Augstie Tatri',
    'Zakopane',
    2499,
    'Augstākais punkts Polijā uz Slovākijas robežas.',
    'https://stat.gov.pl/files/gfx/portalinformacyjny/pl/defaultaktualnosci/5515/1/27/1/maly_rocznik_statystyczny_polski_2025.pdf'
)
ON CONFLICT (country_id, name, type) DO NOTHING;

-- Pārējās kalnu virsotnes
INSERT INTO locations (
    country_id,
    name,
    type,
    mountain_range,
    nearest_town,
    elevation_m,
    description,
    source_url
)
VALUES
(
    (SELECT id FROM countries WHERE name = 'Polija'),
    'Śnieżka',
    'peak',
    'Karkonoši',
    'Karpacz',
    1603,
    'Augstākā Karkonošu kalnu virsotne.',
    'https://en.wikipedia.org/wiki/Sněžka'
),
(
    (SELECT id FROM countries WHERE name = 'Slovākija'),
    'Gerlachovský štít',
    'peak',
    'Augstie Tatri',
    'Poprad',
    2655,
    'Augstākā virsotne Slovākijā un Karpatos.',
    'https://en.wikipedia.org/wiki/Gerlachovský_štít'
),
(
    (SELECT id FROM countries WHERE name = 'Slovākija'),
    'Kriváň',
    'peak',
    'Augstie Tatri',
    'Štrbské Pleso',
    2495,
    'Viena no Slovākijas pazīstamākajām virsotnēm.',
    'https://en.wikipedia.org/wiki/Kriváň_(peak)'
),
(
    (SELECT id FROM countries WHERE name = 'Austrija'),
    'Großglockner',
    'peak',
    'Augstie Taueri',
    'Heiligenblut',
    3798,
    'Augstākā kalnu virsotne Austrijā.',
    'https://en.wikipedia.org/wiki/Grossglockner'
),
(
    (SELECT id FROM countries WHERE name = 'Austrija'),
    'Schneeberg',
    'peak',
    'Ziemeļu Kaļķakmens Alpi',
    'Puchberg am Schneeberg',
    2076,
    'Augstākā virsotne Lejasaustrijā.',
    'https://en.wikipedia.org/wiki/Schneeberg_(Alps)'
),
(
    (SELECT id FROM countries WHERE name = 'Vācija'),
    'Zugspitze',
    'peak',
    'Vetteršteina kalni',
    'Garmisch-Partenkirchen',
    2962,
    'Augstākā kalnu virsotne Vācijā.',
    'https://en.wikipedia.org/wiki/Zugspitze'
),
(
    (SELECT id FROM countries WHERE name = 'Vācija'),
    'Watzmann',
    'peak',
    'Berhtesgādenes Alpi',
    'Berchtesgaden',
    2713,
    'Kalnu masīvs Bavārijas Alpos.',
    'https://en.wikipedia.org/wiki/Watzmann'
),
(
    (SELECT id FROM countries WHERE name = 'Itālija'),
    'Gran Paradiso',
    'peak',
    'Graju Alpi',
    'Cogne',
    4061,
    'Augstākā virsotne, kas pilnībā atrodas Itālijā.',
    'https://en.wikipedia.org/wiki/Gran_Paradiso'
),
(
    (SELECT id FROM countries WHERE name = 'Itālija'),
    'Marmolada',
    'peak',
    'Dolomīti',
    'Canazei',
    3343,
    'Augstākā Dolomītu kalnu virsotne.',
    'https://en.wikipedia.org/wiki/Marmolada'
)
ON CONFLICT (country_id, name, type) DO NOTHING;
-- Sākotnējie dati par pārgājienu takām
INSERT INTO locations (
    country_id,
    name,
    type,
    mountain_range,
    nearest_town,
    elevation_m,
    distance_km,
    difficulty,
    description,
    source_url
)
VALUES
(
    (SELECT id FROM countries WHERE name = 'Slovākija'),
    'Hrebienok – Velické Pleso',
    'trail',
    'Augstie Tatri',
    'Starý Smokovec',
    1670,
    11.4,
    'medium',
    'Pārgājiens līdz kalnu ezeram un atpakaļ.',
    'https://regiontatry.sk/en/objekty/via-the-tatra-highway-to-velicke-pleso'
),
(
    (SELECT id FROM countries WHERE name = 'Austrija'),
    'Gosausee',
    'trail',
    'Dahšteina kalni',
    'Gosau',
    NULL,
    4.2,
    'easy',
    'Apļveida pārgājiens apkārt kalnu ezeram.',
    'https://www.salzkammergut.at/en/advent/advent-markets/dachstein/oesterreich-tour/detail/430000685/tour-around-the-lake-gosau.html'
),
(
    (SELECT id FROM countries WHERE name = 'Itālija'),
    'Lago di Braies',
    'trail',
    'Dolomīti',
    'Braies',
    1531,
    3.6,
    'easy',
    'Apļveida pārgājiens apkārt Dolomītu kalnu ezeram.',
    'https://www.pustertal.org/en/leisure-activities/mountains-and-hiking/hiking-in-alta-pusteria-three-peaks/lake-braies-circular-hike/'
)
ON CONFLICT (country_id, name, type) DO NOTHING;

-- Pārējās pārgājienu takas
INSERT INTO locations (
    country_id,
    name,
    type,
    mountain_range,
    nearest_town,
    elevation_m,
    distance_km,
    difficulty,
    description,
    source_url
)
VALUES
(
    (SELECT id FROM countries WHERE name = 'Polija'),
    'Dolina Kościeliska',
    'trail',
    'Rietumu Tatri',
    'Zakopane',
    1118,
    11.0,
    'easy',
    'Pārgājiens pa kalnu ieleju no Kiry un atpakaļ.',
    'https://www.zakopane.pl/strefa-turystyczna/turystyka/wycieczki-gorskie-latem/szlaki-lato/dolina-koscieliska'
),
(
    (SELECT id FROM countries WHERE name = 'Polija'),
    'Morskie Oko',
    'trail',
    'Augstie Tatri',
    'Zakopane',
    NULL,
    16.0,
    'medium',
    'Pārgājiens līdz kalnu ezeram un atpakaļ.',
    NULL
),
(
    (SELECT id FROM countries WHERE name = 'Slovākija'),
    'Popradské Pleso',
    'trail',
    'Augstie Tatri',
    'Štrbské Pleso',
    1500,
    9.0,
    'easy',
    'Pārgājiens pa asfaltētu ceļu līdz kalnu ezeram un atpakaļ.',
    'https://regiontatry.sk/en/objekty/on-the-asphalt-road-to-poprad-lake'
),
(
    (SELECT id FROM countries WHERE name = 'Austrija'),
    'Schafberg',
    'trail',
    'Salzkammergut kalni',
    'St. Wolfgang',
    NULL,
    12.0,
    'hard',
    'Pārgājiens līdz Schafberg virsotnei un atpakaļ.',
    NULL
),
(
    (SELECT id FROM countries WHERE name = 'Vācija'),
    'Hintersee',
    'trail',
    'Berhtesgādenes Alpi',
    'Ramsau',
    NULL,
    2.7,
    'easy',
    'Apļveida pastaigu taka apkārt kalnu ezeram.',
    'https://www.berchtesgaden.de/touren/prinzregent-luitpold-weg-rund-um-den-hintersee'
),
(
    (SELECT id FROM countries WHERE name = 'Vācija'),
    'Partnachklamm',
    'trail',
    'Vetteršteina kalni',
    'Garmisch-Partenkirchen',
    NULL,
    5.0,
    'medium',
    'Pārgājiens cauri kalnu aizai un atpakaļ.',
    NULL
),
(
    (SELECT id FROM countries WHERE name = 'Itālija'),
    'Tre Cime di Lavaredo',
    'trail',
    'Dolomīti',
    'Misurina',
    NULL,
    10.0,
    'medium',
    'Apļveida pārgājiens apkārt trim kalnu virsotnēm.',
    NULL
)
ON CONFLICT (country_id, name, type) DO NOTHING;
-- Informācijas avotu papildināšana

UPDATE locations
SET source_url = 'https://tpn.gov.pl/morskie-oko-w-pigulce'
WHERE name = 'Morskie Oko'
AND type = 'trail';

UPDATE locations
SET source_url = 'https://www.salzkammergut.at/en/oesterreich-tour/detail/430008709/schafberg-via-dorneralm.html'
WHERE name = 'Schafberg'
AND type = 'trail';

UPDATE locations
SET source_url = 'https://www.partnachklamm.de/en/index.php'
WHERE name = 'Partnachklamm'
AND type = 'trail';

UPDATE locations
SET source_url = 'https://www.dolomiti.it/en/itineraries/trekking/tour-of-the-three-peaks-of-lavaredo',
    distance_km = 9.50,
    elevation_m = 2454
WHERE name = 'Tre Cime di Lavaredo'
AND type = 'trail';
