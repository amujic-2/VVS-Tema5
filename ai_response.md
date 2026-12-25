# Analiza i testiranje sistema Flight Booking System

Na osnovu dostavljene funkcionalne specifikacije, testiranje funkcije book_flight(age, ticket_class, baggage_weight, is_member) izvršit ćemo primjenom sljedećih tehnika:
- Equivalence Partitioning (EP) – podjela ulaznih vrijednosti na validne i nevalidne klase ekvivalencije.
- Boundary Value Analysis (BVA) – analiza graničnih vrijednosti.
- Decision Table Testing – analiza kombinacija i međuzavisnosti ulaznih parametara.
- Error Guessing – identifikacija skrivenih domena i potencijalnih grešaka.
- Parametrizovano testiranje – automatizacija testnih slučajeva korištenjem Pytest frameworka.
Testiranje se zasniva na principu Black Box Testing, odnosno isključivo na funkcionalnoj specifikaciji, bez analize interne implementacije funkcije.

## 1. Identifikacija klasa ekvivalencije

### 1.1. Starost putnika – age

Starost mora biti cijeli broj između 0 i 120, uključujući granične vrijednosti.

Postoje dvije validne klase zbog različitih pravila obračunavanja popusta.

| ID | Klasa ekvivalencije | Reprezentativne vrijednosti | Status |
| --- | --- | --- | --- |
| A1 | Cijeli broj od 0 do 17 | 0, 10, 17 | Validna |
| A2 | Cijeli broj od 18 do 120 | 18, 25, 120 | Validna |
| A3 | Cijeli broj manji od 0 | -1, -5 | Nevalidna |
| A4 | Cijeli broj veći od 120 | 121, 150 | Nevalidna |
| A5 | Decimalni broj | 15.5, 25.0 | Nevalidna |
| A6 | Tekstualna vrijednost | "25", "abc" | Nevalidna |
| A7 | Logička vrijednost | True, False | Nevalidna |
| A8 | Nedostajuća vrijednost | None | Nevalidna |
| A9 | Ostali nepodržani tipovi | [25], {} | Nevalidna |

Klasa A1 ostvaruje popust od 20%, dok klasa A2 ne ostvaruje starosni popust.

### 1.2. Klasa karte – ticket_class

Dozvoljene su isključivo tekstualne vrijednosti Economy i Business, uz poštovanje velikih i malih slova.

| ID | Klasa ekvivalencije | Reprezentativne vrijednosti | Status |
| --- | --- | --- | --- |
| T1 | Economy klasa | "Economy" | Validna |
| T2 | Business klasa | "Business" | Validna |
| T3 | Nepodržana klasa | "First", "Premium" | Nevalidna |
| T4 | Neispravna velika i mala slova | "economy", "BUSINESS" | Nevalidna |
| T5 | Prazan tekst | "" | Nevalidna |
| T6 | Tekst sa dodatnim razmacima | " Economy", "Business " | Nevalidna |
| T7 | Numerička vrijednost | 100, 1.5 | Nevalidna |
| T8 | Logička vrijednost | True | Nevalidna |
| T9 | Nedostajuća vrijednost | None | Nevalidna |
| T10 | Ostali nepodržani tipovi | ["Economy"], {} | Nevalidna |

Klasa karte direktno određuje osnovnu cijenu i maksimalnu dozvoljenu težinu prtljaga.

### 1.3. Težina prtljaga – baggage_weight

Težina prtljaga predstavlja zavisni ulazni parametar jer njena validnost zavisi od odabrane klase karte.

| ID | Klasa ekvivalencije | Reprezentativne vrijednosti | Economy | Business |
| --- | --- | --- | --- | --- |
| B1 | Od 0 do 20 kg | 0.0, 10.5, 20.0 | Validna | Validna |
| B2 | Više od 20 do 40 kg | 20.01, 30.0, 40.0 | Nevalidna | Validna |
| B3 | Više od 40 kg | 40.01, 50.0 | Nevalidna | Nevalidna |
| B4 | Negativna težina | -0.01, -5.0 | Nevalidna | Nevalidna |
| B5 | NaN | float("nan") | Nevalidna | Nevalidna |
| B6 | Pozitivna beskonačnost | float("inf") | Nevalidna | Nevalidna |
| B7 | Negativna beskonačnost | float("-inf") | Nevalidna | Nevalidna |
| B8 | Tekstualna vrijednost | "15.0" | Nevalidna | Nevalidna |
| B9 | Logička vrijednost | True, False | Nevalidna | Nevalidna |
| B10 | Nedostajuća vrijednost | None | Nevalidna | Nevalidna |
| B11 | Ostali nepodržani tipovi | [15.0], 2+3j | Nevalidna | Nevalidna |

Napomena o tipu podatka: Iako specifikacija navodi tip float, u primjerima rezervacija koriste se i cijeli brojevi za težinu prtljaga. Zbog toga se konačne nenegativne vrijednosti tipa int smatraju prihvatljivim numeričkim ulazima, pod uslovom da zadovoljavaju ograničenje klase karte. Ovo predstavlja interpretaciju specifikacije, a ne dodatno poslovno pravilo.

### 1.4. Program lojalnosti – is_member

Parametar mora biti isključivo logičkog tipa bool.

| ID | Klasa ekvivalencije | Reprezentativne vrijednosti | Status |
| --- | --- | --- | --- |
| M1 | Član programa lojalnosti | True | Validna |
| M2 | Nije član programa lojalnosti | False | Validna |
| M3 | Cijeli broj | 0, 1, 2 | Nevalidna |
| M4 | Decimalni broj | 0.0, 1.0 | Nevalidna |
| M5 | Tekstualna vrijednost | "True", "False", "" | Nevalidna |
| M6 | Nedostajuća vrijednost | None | Nevalidna |
| M7 | Ostali nepodržani tipovi | [], {} | Nevalidna |

Članovi ostvaruju dodatni popust od 10%, nezavisno od starosti i klase karte.

## 2. Analiza graničnih vrijednosti

Granične vrijednosti predstavljaju područja u kojima se često pojavljuju softverske greške, posebno prilikom korištenja operatora poređenja.

### 2.1. Granične vrijednosti starosti

| Granica | Ispod granice | Na granici | Iznad granice |
| --- | --- | --- | --- |
| Minimalna starost | -1 | 0 | 1 |
| Posljednja godina sa popustom | 16 | 17 | 18 |
| Prva godina bez popusta | 17 | 18 | 19 |
| Maksimalna starost | 119 | 120 | 121 |

Vrijednosti 17 i 18 posebno su značajne jer predstavljaju prelazak između dvije validne klase sa različitim pravilima izračunavanja cijene.

### 2.2. Granične vrijednosti prtljaga

**Legenda:** Validno / Nevalidno

| Granica | Ispod granice | Na granici | Iznad granice |
| --- | --- | --- | --- |
| Minimalna težina | -0.01 | 0.0 | 0.01 |
| Economy maksimum | 19.99 | 20.0 | 20.01 |
| Business maksimum | 39.99 | 40.0 | 40.01 |

Za testiranje realnih brojeva odabran je korak od 0.01 kg. Specifikacija ne propisuje preciznost mjerenja prtljaga, tako da je ovaj korak odabran kao praktična reprezentativna vrijednost, a ne kao najmanji mogući korak.

Za parametre ticket_class i is_member ne postoji numerička analiza graničnih vrijednosti jer predstavljaju diskretne skupove dozvoljenih vrijednosti.

## 3. Analiza međuzavisnosti ulaznih parametara

### 3.1. Zavisnost klase karte i težine prtljaga

Najznačajnija međuzavisnost postoji između parametara ticket_class i baggage_weight.

Težina od 30 kg nije sama po sebi nevalidna. Njena validnost zavisi od klase karte.

| Težina prtljaga | Economy | Business |
| --- | --- | --- |
| Manja od 0 kg | ValueError | ValueError |
| Od 0 do 20 kg | Prihvaćeno | Prihvaćeno |
| Više od 20 do 40 kg | ValueError | Prihvaćeno |
| Više od 40 kg | ValueError | ValueError |
| Nekonačna vrijednost | ValueError | ValueError |

Iz navedenog proizlazi da se težina prtljaga ne može u potpunosti testirati nezavisno od klase karte.

### 3.2. Zavisnost starosti i članstva

Starosni popust i popust za članstvo se sabiraju.

| Starost | Članstvo | Starosni popust | Popust za članstvo | Ukupni popust |
| --- | --- | --- | --- | --- |
| 0–17 | False | 20% | 0% | 20% |
| 0–17 | True | 20% | 10% | 30% |
| 18–120 | False | 0% | 0% | 0% |
| 18–120 | True | 0% | 10% | 10% |

Posebno je važno testirati slučaj u kojem putnik ostvaruje oba popusta, jer postoji mogućnost da implementacija primijeni popuste uzastopno umjesto da ih sabere.

Na primjer, za Economy kartu:

Ispravan obračun:
`100 × (1 − 0.20 − 0.10) = 70 EUR`

Neispravan uzastopni obračun:
`100 × 0.80 × 0.90 = 72 EUR`

Očekivani rezultat prema specifikaciji je 70 EUR.

### 3.3. Tabela odluka za izračunavanje cijene

Sljedeća tabela prikazuje svih osam kombinacija validnih klasa starosti, klase karte i članstva, uz pretpostavku da je težina prtljaga dozvoljena.

| ID | Starost | Klasa | Članstvo | Popust | Konačna cijena |
| --- | --- | --- | --- | --- | --- |
| D1 | 0–17 | Economy | False | 20% | 80 EUR |
| D2 | 0–17 | Economy | True | 30% | 70 EUR |
| D3 | 18–120 | Economy | False | 0% | 100 EUR |
| D4 | 18–120 | Economy | True | 10% | 90 EUR |
| D5 | 0–17 | Business | False | 20% | 200 EUR |
| D6 | 0–17 | Business | True | 30% | 175 EUR |
| D7 | 18–120 | Business | False | 0% | 250 EUR |
| D8 | 18–120 | Business | True | 10% | 225 EUR |

### Poređenje konačnih cijena

| Putnici | Economy | Business |
| --- | --- | --- |
| Odrasli, bez članstva | 100 € | 250 € |
| Odrasli, sa članstvom | 90 € | 225 € |
| Maloljetni, bez članstva | 80 € | 200 € |
| Maloljetni, sa članstvom | 70 € | 175 € |

### 3.4. Zavisnost svih ulaznih parametara

Rezervacija je validna samo ako su sva četiri ulazna parametra validna i ako je njihova kombinacija dozvoljena.

Nevalidan parametar ne smije postati validan zbog vrijednosti nekog drugog parametra. Na primjer, članstvo u programu lojalnosti ne omogućava prekoračenje dozvoljene težine prtljaga.

## 4. Identifikacija skrivenih domena i rubnih slučajeva

Skrivene domene predstavljaju vrijednosti i kombinacije koje nisu detaljno navedene u primjerima rezervacija, ali proizlaze iz definisanih poslovnih pravila.

| ID | Skrivena domena | Primjer | Očekivani rezultat |
| --- | --- | --- | --- |
| H1 | Bool kao podtip int u Pythonu | age=True | ValueError |
| H2 | Decimalni broj sa cijelom vrijednošću | age=25.0 | ValueError |
| H3 | Broj predstavljen kao tekst | age="25" | ValueError |
| H4 | NaN vrijednost | baggage_weight=float("nan") | ValueError |
| H5 | Pozitivna beskonačnost | baggage_weight=float("inf") | ValueError |
| H6 | Negativna beskonačnost | baggage_weight=float("-inf") | ValueError |
| H7 | Negativna nula | baggage_weight=-0.0 | Prihvaćeno |
| H8 | Razlika velikih i malih slova | ticket_class="economy" | ValueError |
| H9 | Dodatni razmaci | ticket_class="Economy " | ValueError |
| H10 | Numerička zamjena za bool | is_member=1 | ValueError |
| H11 | Tekstualna zamjena za bool | is_member="False" | ValueError |
| H12 | Nedostajuće vrijednosti | None | ValueError |
| H13 | Istovremena primjena oba popusta | Maloljetnik sa članstvom | Popust 30% |
| H14 | Više nevalidnih parametara | Starost -5 i prtljag 50 kg | ValueError |
| H15 | Prekoračenje težine uz članstvo | Economy, 30 kg, True | ValueError |
| H16 | Cijeli broj kao težina prtljaga | baggage_weight=15 | Prihvaćeno |

#### Specifičnosti Python programskog jezika

#### Logičke vrijednosti kao cijeli brojevi

U Pythonu je bool podtip tipa int. Zbog toga izraz:

```python
isinstance(True, int)
```

vraća True.

Međutim, prema funkcionalnoj specifikaciji, starost mora predstavljati cijeli broj godina, a ne logičku vrijednost. Zato je potrebno testirati i True i False kao nevalidne vrijednosti starosti.

#### NaN vrijednost

Vrijednost NaN može proći kroz neadekvatno implementirane provjere numeričkog opsega. Specifikacija izričito zahtijeva konačan realan broj, zbog čega se ova vrijednost mora odbiti.

#### Negativna nula

Vrijednost -0.0 numerički je jednaka vrijednosti 0.0. Pošto je minimalna dozvoljena težina 0 kg, negativna nula treba biti prihvaćena.

#### Zaokruživanje cijene

Specifikacija zahtijeva zaokruživanje cijene na dvije decimale. Međutim, sve dozvoljene kombinacije osnovnih cijena i popusta daju cijene koje matematički predstavljaju cijele brojeve.

Zbog toga nije moguće izolovano testirati algoritam zaokruživanja na cijeni koja ima više od dvije značajne decimale bez uvođenja poslovnih pravila koja nisu dio specifikacije. Također, nije propisano da rezultat mora biti tekstualno formatiran kao "100.00".

## 5. Generisanje testnih slučajeva

Testni slučajevi podijeljeni su u sljedeće kategorije:
**70 testnih slučajeva**

| Kategorija | Broj testova |
| --- | ---: |
| Validne rezervacije i granične vrijednosti | 23 |
| Nevalidna starost | 12 |
| Nevalidna klasa karte | 10 |
| Nevalidna težina prtljaga | 11 |
| Nevalidno članstvo | 10 |
| Nevalidne kombinacije parametara | 4 |

- Pozitivni testovi: 23
- Negativni testovi: 47

### 5.1. Validni testni slučajevi

Ovi testni slučajevi obuhvataju sve kombinacije obračunavanja popusta, granične vrijednosti starosti i težine prtljaga te određene skrivene domene.

| ID | age | ticket_class | baggage_weight | is_member | Očekivana cijena (EUR) |
| --- | --- | --- | --- | --- | --- |
| TC01 | 25 | Economy | 15.0 | False | 100.00 |
| TC02 | 15 | Economy | 10.0 | False | 80.00 |
| TC03 | 25 | Economy | 15.0 | True | 90.00 |
| TC04 | 15 | Economy | 10.0 | True | 70.00 |
| TC05 | 25 | Business | 30.0 | False | 250.00 |
| TC06 | 15 | Business | 35.0 | False | 200.00 |
| TC07 | 25 | Business | 30.0 | True | 225.00 |
| TC08 | 15 | Business | 35.0 | True | 175.00 |
| TC09 | 0 | Economy | 10.0 | False | 80.00 |
| TC10 | 1 | Economy | 10.0 | False | 80.00 |
| TC11 | 16 | Economy | 10.0 | False | 80.00 |
| TC12 | 17 | Economy | 10.0 | False | 80.00 |
| TC13 | 18 | Economy | 10.0 | False | 100.00 |
| TC14 | 19 | Economy | 10.0 | False | 100.00 |
| TC15 | 119 | Economy | 10.0 | False | 100.00 |
| TC16 | 120 | Economy | 10.0 | False | 100.00 |
| TC17 | 25 | Economy | 0.0 | False | 100.00 |
| TC18 | 25 | Economy | 0.01 | False | 100.00 |
| TC19 | 25 | Economy | 19.99 | False | 100.00 |
| TC20 | 25 | Economy | 20.0 | False | 100.00 |
| TC21 | 25 | Business | 39.99 | False | 250.00 |
| TC22 | 25 | Business | 40.0 | False | 250.00 |
| TC23 | 25 | Economy | -0.0 | False | 100.00 |

### 5.2. Testni slučajevi nevalidne starosti

Za sve testove u ovoj tabeli ostali parametri imaju fiksne validne vrijednosti:

```python
ticket_class="Economy", baggage_weight=10.0, is_member=False
```

| ID | age | Razlog odbijanja | Očekivani rezultat |
| --- | --- | --- | --- |
| TC24 | -1 | Ispod minimalne granice | ValueError |
| TC25 | -5 | Negativna starost | ValueError |
| TC26 | 121 | Iznad maksimalne granice | ValueError |
| TC27 | 150 | Starost izvan opsega | ValueError |
| TC28 | 15.5 | Decimalna starost | ValueError |
| TC29 | 25.0 | Neispravan tip podatka | ValueError |
| TC30 | "25" | Tekst umjesto broja | ValueError |
| TC31 | "abc" | Nen numerički tekst | ValueError |
| TC32 | True | Logička vrijednost | ValueError |
| TC33 | False | Logička vrijednost | ValueError |
| TC34 | None | Nedostajuća vrijednost | ValueError |
| TC35 | [25] | Nepodržani tip podatka | ValueError |

### 5.3. Testni slučajevi nevalidne klase karte

Fiksni validni parametri:

```python
age=25, baggage_weight=10.0, is_member=False
```

| ID | ticket_class | Razlog odbijanja | Očekivani rezultat |
| --- | --- | --- | --- |
| TC36 | "First" | Nepodržana klasa | ValueError |
| TC37 | "economy" | Mala početna slova | ValueError |
| TC38 | "BUSINESS" | Velika slova | ValueError |
| TC39 | "" | Prazan tekst | ValueError |
| TC40 | " Economy" | Početni razmak | ValueError |
| TC41 | "Business " | Završni razmak | ValueError |
| TC42 | 100 | Numerička vrijednost | ValueError |
| TC43 | True | Logička vrijednost | ValueError |
| TC44 | None | Nedostajuća vrijednost | ValueError |
| TC45 | ["Economy"] | Nepodržani tip podatka | ValueError |

### 5.4. Testni slučajevi nevalidne težine prtljaga

Fiksni validni parametri:

```python
age=25, is_member=False
```

| ID | ticket_class | baggage_weight | Očekivani rezultat |
| --- | --- | --- | --- |
| TC46 | Economy | -0.01 | ValueError |
| TC47 | Business | -5.0 | ValueError |
| TC48 | Economy | 20.01 | ValueError |
| TC49 | Business | 40.01 | ValueError |
| TC50 | Economy | NaN | ValueError |
| TC51 | Economy | +Infinity | ValueError |
| TC52 | Business | -Infinity | ValueError |
| TC53 | Economy | "15.0" | ValueError |
| TC54 | Economy | True | ValueError |
| TC55 | Economy | None | ValueError |
| TC56 | Economy | [15.0] | ValueError |

### 5.5. Testni slučajevi nevalidnog članstva

Fiksni validni parametri:

```python
age=25, ticket_class="Economy", baggage_weight=10.0
```

| ID | is_member | Razlog odbijanja | Očekivani rezultat |
| --- | --- | --- | --- |
| TC57 | 0 | Cijeli broj | ValueError |
| TC58 | 1 | Cijeli broj | ValueError |
| TC59 | 2 | Cijeli broj | ValueError |
| TC60 | 0.0 | Decimalni broj | ValueError |
| TC61 | 1.0 | Decimalni broj | ValueError |
| TC62 | "True" | Tekstualna vrijednost | ValueError |
| TC63 | "False" | Tekstualna vrijednost | ValueError |
| TC64 | "" | Prazan tekst | ValueError |
| TC65 | None | Nedostajuća vrijednost | ValueError |
| TC66 | [] | Nepodržani tip podatka | ValueError |

### 5.6. Testni slučajevi nevalidnih kombinacija

| ID | age | ticket_class | baggage_weight | is_member | Očekivani rezultat |
| --- | --- | --- | --- | --- | --- |
| TC67 | 25 | Economy | 30 | False | ValueError |
| TC68 | 15 | Economy | 30.0 | True | ValueError |
| TC69 | -5 | Economy | 50.0 | False | ValueError |
| TC70 | 121 | First | -1.0 | "True" | ValueError |

Svrha ovih testova je provjera da sistem odbija rezervaciju čak i kada putnik ostvaruje popuste ili kada je istovremeno prisutno više nevalidnih ulaznih parametara.

## 6. Implementacija parametrizovanih Pytest testova

U projektu je potrebno kreirati datoteku test_flight_booking.py.

Predložena struktura projekta:

```text
flight-booking-system/
    flight_booking.py
    test_flight_booking.py
```

Sljedeći kod implementira svih 70 prethodno definisanih testnih slučajeva. Svaki test ima jedinstveni identifikator radi lakšeg povezivanja rezultata testiranja sa tabelama.

#### Kompletan sadržaj datoteke test_flight_booking.py

> Napomena o formatu: u priloženom prvom odgovoru ovaj isječak završava na početku druge grupe testova. Kompletan kod sačuvan je u drugom odgovoru.

```python
import pytest
from flight_booking import book_flight

# ==========================================================

# 1. VALIDNE REZERVACIJE I GRANICNE VRIJEDNOSTI

# ==========================================================

@pytest.mark.parametrize(
    "age, ticket_class, baggage_weight, is_member, expected",
    [
        # Sve kombinacije klase, starosti i clanstva
        pytest.param(25, "Economy", 15.0, False, 100.00, id="TC01"),
        pytest.param(15, "Economy", 10.0, False, 80.00, id="TC02"),
        pytest.param(25, "Economy", 15.0, True, 90.00, id="TC03"),
        pytest.param(15, "Economy", 10.0, True, 70.00, id="TC04"),

        pytest.param(25, "Business", 30.0, False, 250.00, id="TC05"),
        pytest.param(15, "Business", 35.0, False, 200.00, id="TC06"),
        pytest.param(25, "Business", 30.0, True, 225.00, id="TC07"),
        pytest.param(15, "Business", 35.0, True, 175.00, id="TC08"),

        # Granicne vrijednosti starosti
        pytest.param(0, "Economy", 10.0, False, 80.00, id="TC09"),
        pytest.param(1, "Economy", 10.0, False, 80.00, id="TC10"),
        pytest.param(16, "Economy", 10.0, False, 80.00, id="TC11"),
        pytest.param(17, "Economy", 10.0, False, 80.00, id="TC12"),
        pytest.param(18, "Economy", 10.0, False, 100.00, id="TC13"),
        pytest.param(19, "Economy", 10.0, False, 100.00, id="TC14"),
        pytest.param(119, "Economy", 10.0, False, 100.00, id="TC15"),
        pytest.param(120, "Economy", 10.0, False, 100.00, id="TC16"),

        # Granicne vrijednosti prtljaga
        pytest.param(25, "Economy", 0.0, False, 100.00, id="TC17"),
        pytest.param(25, "Economy", 0.01, False, 100.00, id="TC18"),
        pytest.param(25, "Economy", 19.99, False, 100.00, id="TC19"),
        pytest.param(25, "Economy", 20.0, False, 100.00, id="TC20"),
        pytest.param(25, "Business", 39.99, False, 250.00, id="TC21"),
        pytest.param(25, "Business", 40.0, False, 250.00, id="TC22"),

        # Skrivena domena - negativna nula
        pytest.param(25, "Economy", -0.0, False, 100.00, id="TC23"),
    ]
)
def test_valid_booking(
    age, ticket_class, baggage_weight, is_member, expected
):
    result = book_flight(
        age, ticket_class, baggage_weight, is_member
    )

    assert result == expected

# ==========================================================

# 2. NEVALIDNA STAROST

# ==========================================================

@pytest.mark.parametrize(
    "age",
```

### 6.1. Objašnjenje implementacije

Dekorator @pytest.mark.parametrize omogućava da se ista testna funkcija izvrši više puta sa različitim ulaznim vrijednostima.

Na primjer:
```python
@pytest.mark.parametrize(
    "age",
    [
        pytest.param(-1, id="TC24"),
        pytest.param(121, id="TC26"),
    ]
)
def test_invalid_age(age):
    with pytest.raises(ValueError):
        book_flight(age, "Economy", 10.0, False)
```

Iako je definisana samo jedna testna funkcija, Pytest će je izvršiti dva puta i svaki slučaj evidentirati zasebno.

Za pozitivne testne slučajeve koristi se:

```python
assert result == expected
```

Na ovaj način provjerava se da li je dobijena cijena jednaka očekivanoj cijeni izračunatoj na osnovu funkcionalne specifikacije.

Za negativne testne slučajeve koristi se:

```python
with pytest.raises(ValueError):
```

Test prolazi samo ako funkcija prijavi izuzetak tipa ValueError ili njegovog podtipa. Ukoliko funkcija prihvati nevalidne podatke ili prijavi nepovezanu vrstu izuzetka, test neće proći.

### 6.2. Pokretanje testova

U terminalu unutar Visual Studio Code potrebno je instalirati Pytest, ukoliko već nije instaliran:

```bash
python -m pip install pytest
```

Nakon toga pokrenuti testove:

```bash
python -m pytest test_flight_booking.py -v
```

Za prikaz svih prikupljenih testnih slučajeva bez njihovog izvršavanja moguće je koristiti:

```bash
python -m pytest --collect-only -q
```

Ukoliko implementacija funkcije zadovoljava sve testirane zahtjeve funkcionalne specifikacije, očekuje se sljedeći rezultat:
Terminal — ilustracija očekivanog rezultata

## 7. Obrazloženje odabranog pristupa

Za testiranje sistema odabrano je ukupno 70 testnih slučajeva. Broj testova nije određen proizvoljno, već na osnovu identifikovanih klasa ekvivalencije, graničnih vrijednosti, međuzavisnosti parametara i potencijalnih skrivenih domena.

Primijenjeni pristup kombinuje sljedeće metode:

### 7.1. Pokrivanje klasa ekvivalencije

Iz svake identifikovane klase odabrana je najmanje jedna reprezentativna vrijednost. Na taj način se smanjuje potreba za testiranjem velikog broja vrijednosti koje bi prema specifikaciji trebale imati isto ponašanje.

### 7.2. Testiranje graničnih vrijednosti

Posebna pažnja posvećena je vrijednostima oko minimalne i maksimalne starosti, prelasku između 17 i 18 godina te maksimalnim težinama prtljaga od 20 i 40 kg.

### 7.3. Izolovano testiranje nevalidnih parametara

Prilikom testiranja jednog nevalidnog parametra ostali parametri zadržavaju validne vrijednosti. Ovaj pristup olakšava identifikaciju uzroka greške i smanjuje mogućnost da jedna greška prikrije drugu.

### 7.4. Kombinovano testiranje

Testirano je svih osam kombinacija koje određuju konačnu cijenu karte. Dodatno su odabrane kombinacije klase karte i težine prtljaga, kao i kombinacije sa više istovremeno nevalidnih parametara.

### 7.5. Testiranje skrivenih domena

Uključene su specifične vrijednosti programskog jezika Python, kao što su NaN, beskonačnost, None, logičke vrijednosti predstavljene kao brojevi i negativna nula.

### 7.6. Nezavisno određivanje očekivanih rezultata

Očekivane cijene unaprijed su izračunate prema funkcionalnoj specifikaciji i direktno navedene u testnim podacima. Testovi ne koriste implementaciju funkcije za izračunavanje vlastitih očekivanih rezultata, jer bi takav pristup mogao ponoviti istu grešku koja postoji u implementaciji.

Nije korišten potpuni Kartezijev proizvod svih mogućih ulaznih vrijednosti, jer bi to rezultiralo velikim brojem redundantnih testova. Umjesto toga, odabrano je ciljano kombinovanje vrijednosti kojim se postiže široka funkcionalna pokrivenost uz razuman broj testnih slučajeva.

## 8. Zaključak

Na osnovu dostavljene funkcionalne specifikacije identifikovane su validne i nevalidne klase ekvivalencije za sva četiri ulazna parametra sistema Flight Booking System.

Analizirane su granične vrijednosti, međuzavisnosti parametara i skrivene domene koje mogu uticati na ispravnost sistema.

Generisano je ukupno 70 testnih slučajeva, od čega 23 pozitivna i 47 negativnih. Svi testni slučajevi implementirani su korištenjem Pytest frameworka i dekoratora @pytest.mark.parametrize.

Predloženi skup testova omogućava provjeru validacije ulaznih podataka, ograničenja težine prtljaga, pravilnog sabiranja popusta, izračunavanja konačne cijene i odbijanja nevalidnih rezervacija.

Testovi su izvedeni isključivo iz funkcionalne specifikacije, bez oslanjanja na internu implementaciju funkcije.

Ograničenja predloženog skupa su nejasnoća specifikacije u vezi s prihvatanjem težine tipa int, nemogućnost izolovanog testiranja zaokruživanja i činjenica da nisu iscrpno testirane sve moguće kombinacije ulaznih vrijednosti. Prolazak svih 70 testova pružio bi dobar nivo povjerenja u funkcionalnu ispravnost sistema, ali ne bi predstavljao dokaz potpunog odsustva grešaka.

---

# Drugi AI odgovor – kompletan Python kod

```python
import pytest
from flight_booking import book_flight


# ==========================================================
# 1. VALIDNE REZERVACIJE I GRANICNE VRIJEDNOSTI
# ==========================================================

@pytest.mark.parametrize(
    "age, ticket_class, baggage_weight, is_member, expected",
    [
        # Sve kombinacije klase, starosti i clanstva
        pytest.param(25, "Economy", 15.0, False, 100.00, id="TC01"),
        pytest.param(15, "Economy", 10.0, False, 80.00, id="TC02"),
        pytest.param(25, "Economy", 15.0, True, 90.00, id="TC03"),
        pytest.param(15, "Economy", 10.0, True, 70.00, id="TC04"),

        pytest.param(25, "Business", 30.0, False, 250.00, id="TC05"),
        pytest.param(15, "Business", 35.0, False, 200.00, id="TC06"),
        pytest.param(25, "Business", 30.0, True, 225.00, id="TC07"),
        pytest.param(15, "Business", 35.0, True, 175.00, id="TC08"),

        # Granicne vrijednosti starosti
        pytest.param(0, "Economy", 10.0, False, 80.00, id="TC09"),
        pytest.param(1, "Economy", 10.0, False, 80.00, id="TC10"),
        pytest.param(16, "Economy", 10.0, False, 80.00, id="TC11"),
        pytest.param(17, "Economy", 10.0, False, 80.00, id="TC12"),
        pytest.param(18, "Economy", 10.0, False, 100.00, id="TC13"),
        pytest.param(19, "Economy", 10.0, False, 100.00, id="TC14"),
        pytest.param(119, "Economy", 10.0, False, 100.00, id="TC15"),
        pytest.param(120, "Economy", 10.0, False, 100.00, id="TC16"),

        # Granicne vrijednosti prtljaga
        pytest.param(25, "Economy", 0.0, False, 100.00, id="TC17"),
        pytest.param(25, "Economy", 0.01, False, 100.00, id="TC18"),
        pytest.param(25, "Economy", 19.99, False, 100.00, id="TC19"),
        pytest.param(25, "Economy", 20.0, False, 100.00, id="TC20"),
        pytest.param(25, "Business", 39.99, False, 250.00, id="TC21"),
        pytest.param(25, "Business", 40.0, False, 250.00, id="TC22"),

        # Skrivena domena - negativna nula
        pytest.param(25, "Economy", -0.0, False, 100.00, id="TC23"),
    ]
)
def test_valid_booking(
    age, ticket_class, baggage_weight, is_member, expected
):
    result = book_flight(
        age, ticket_class, baggage_weight, is_member
    )

    assert result == expected


# ==========================================================
# 2. NEVALIDNA STAROST
# ==========================================================

@pytest.mark.parametrize(
    "age",
    [
        pytest.param(-1, id="TC24"),
        pytest.param(-5, id="TC25"),
        pytest.param(121, id="TC26"),
        pytest.param(150, id="TC27"),
        pytest.param(15.5, id="TC28"),
        pytest.param(25.0, id="TC29"),
        pytest.param("25", id="TC30"),
        pytest.param("abc", id="TC31"),
        pytest.param(True, id="TC32"),
        pytest.param(False, id="TC33"),
        pytest.param(None, id="TC34"),
        pytest.param([25], id="TC35"),
    ]
)
def test_invalid_age(age):
    with pytest.raises(ValueError):
        book_flight(age, "Economy", 10.0, False)


# ==========================================================
# 3. NEVALIDNA KLASA KARTE
# ==========================================================

@pytest.mark.parametrize(
    "ticket_class",
    [
        pytest.param("First", id="TC36"),
        pytest.param("economy", id="TC37"),
        pytest.param("BUSINESS", id="TC38"),
        pytest.param("", id="TC39"),
        pytest.param(" Economy", id="TC40"),
        pytest.param("Business ", id="TC41"),
        pytest.param(100, id="TC42"),
        pytest.param(True, id="TC43"),
        pytest.param(None, id="TC44"),
        pytest.param(["Economy"], id="TC45"),
    ]
)
def test_invalid_ticket_class(ticket_class):
    with pytest.raises(ValueError):
        book_flight(25, ticket_class, 10.0, False)


# ==========================================================
# 4. NEVALIDNA TEZINA PRTLJAGA
# ==========================================================

@pytest.mark.parametrize(
    "ticket_class, baggage_weight",
    [
        pytest.param("Economy", -0.01, id="TC46"),
        pytest.param("Business", -5.0, id="TC47"),
        pytest.param("Economy", 20.01, id="TC48"),
        pytest.param("Business", 40.01, id="TC49"),
        pytest.param("Economy", float("nan"), id="TC50"),
        pytest.param("Economy", float("inf"), id="TC51"),
        pytest.param("Business", float("-inf"), id="TC52"),
        pytest.param("Economy", "15.0", id="TC53"),
        pytest.param("Economy", True, id="TC54"),
        pytest.param("Economy", None, id="TC55"),
        pytest.param("Economy", [15.0], id="TC56"),
    ]
)
def test_invalid_baggage_weight(ticket_class, baggage_weight):
    with pytest.raises(ValueError):
        book_flight(25, ticket_class, baggage_weight, False)


# ==========================================================
# 5. NEVALIDNO CLANSTVO
# ==========================================================

@pytest.mark.parametrize(
    "is_member",
    [
        pytest.param(0, id="TC57"),
        pytest.param(1, id="TC58"),
        pytest.param(2, id="TC59"),
        pytest.param(0.0, id="TC60"),
        pytest.param(1.0, id="TC61"),
        pytest.param("True", id="TC62"),
        pytest.param("False", id="TC63"),
        pytest.param("", id="TC64"),
        pytest.param(None, id="TC65"),
        pytest.param([], id="TC66"),
    ]
)
def test_invalid_membership(is_member):
    with pytest.raises(ValueError):
        book_flight(25, "Economy", 10.0, is_member)


# ==========================================================
# 6. NEVALIDNE KOMBINACIJE PARAMETARA
# ==========================================================

@pytest.mark.parametrize(
    "age, ticket_class, baggage_weight, is_member",
    [
        pytest.param(25, "Economy", 30, False, id="TC67"),
        pytest.param(15, "Economy", 30.0, True, id="TC68"),
        pytest.param(-5, "Economy", 50.0, False, id="TC69"),
        pytest.param(121, "First", -1.0, "True", id="TC70"),
    ]
)
def test_invalid_combinations(
    age, ticket_class, baggage_weight, is_member
):
    with pytest.raises(ValueError):
        book_flight(
            age, ticket_class, baggage_weight, is_member
        )
```
