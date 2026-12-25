
# Funkcionalna specifikacija – Flight Booking System

## 1. Opis sistema

Flight Booking System je jednostavan softverski modul za validaciju rezervacije avionskih karata i izračunavanje konačne cijene karte.

Sistem prima četiri međusobno zavisna ulazna parametra, provjerava njihovu ispravnost i na osnovu poslovnih pravila izračunava cijenu karte.

## 2. Ulazni parametri

|Parametar                      | Naziv          | Tip podatka |
|-------------------------------|----------------|-------------|
|Starost putnika                | age            | int         |
|Klasa karte                    | ticket_class   | str         |
|Težina prtljaga                | baggage_weight | float       |
|Članstvo u programu lojalnosti | is_member      | bool        |

## 3. Poslovna pravila

### 3.1. Starost putnika

- Starost mora biti cijeli broj od 0 do 120.
- Putnici od 0 do 17 godina ostvaruju popust od 20%.
- Putnici od 18 do 120 godina nemaju starosni popust.
- Ostale vrijednosti nisu dozvoljene.

### 3.2. Klasa karte

Sistem podržava dvije klase avionskih karata:

| Klasa   | Osnovna cijena (EUR) | Maksimalna težina prtljaga (kg) |
|---------|----------------------|---------------------------------|
|Economy  | 100                  | 20                              |
|Business | 250                  | 40                              |

- Naziv klase mora biti Economy ili Business.
- Nazivi klasa razlikuju velika i mala slova.
- Ostale vrijednosti nisu dozvoljene.

### 3.3. Težina prtljaga

- Težina prtljaga mora biti konačan realan broj.
- Minimalna dozvoljena težina je 0 kg.
- Maksimalna težina za Economy klasu je 20 kg.
- Maksimalna težina za Business klasu je 40 kg.
- Rezervacija sa nedozvoljenom težinom se odbija.

### 3.4. Program lojalnosti

- Vrijednost True označava člana programa lojalnosti.
- Vrijednost False označava putnika koji nije član.
- Članovi ostvaruju dodatni popust od 10%.
- Parametar mora biti logičkog tipa (bool).

## 4. Izračunavanje cijene

Starosni popust i popust za članstvo se sabiraju.

Ukupni popust = starosni popust + popust za članstvo

Konačna cijena = osnovna cijena * (1 - ukupni popust)

Popusti se u formuli izražavaju decimalnim brojevima.

Konačna cijena se zaokružuje na dvije decimale.

## 5. Izlazni rezultat

U slučaju validnih ulaznih podataka sistem vraća konačnu cijenu avionske karte u eurima.

U slučaju jednog ili više nevalidnih ulaznih podataka sistem odbija rezervaciju i prijavljuje grešku ValueError.

Sistem ne smije prihvatiti rezervaciju ako bilo koji ulazni parametar ili kombinacija parametara nije validna.

## 6. Primjeri rezervacija

| Starost | Klasa   | Prtljag (kg) | Članstvo | Rezultat   |
|---------|---------|--------------|----------|------------|
| 25      | Economy | 15           | False    | 100 EUR    |
| 15      | Economy | 10           | False    | 80 EUR     |
| 25      | Business| 30           | True     | 225 EUR    |
| 15      | Business| 35           | True     | 175 EUR    |
| 25      | Economy | 30           | False    | ValueError |
| -5      | Economy | 10           | False    | ValueError |

## 7. Tehnologije

- Python
- Pytest
- Visual Studio Code
- Git i GitHub

## 8. Napomena

Sistem je razvijen u edukativne svrhe za predmet Verifikacija i validacija softvera.

Poslovna pravila predstavljaju pojednostavljen model rezervacije avionskih karata.



## 9. Naknadno pojašnjenje tipa podatka

Tokom analize AI-generisanih testova uočena je nejasnoća u definisanju tipa podatka za težinu prtljaga.

Sistem prihvata konačne numeričke vrijednosti tipa int i float, dok logičke vrijednosti tipa bool nisu dozvoljene.

Originalna funkcionalna specifikacija korištena tokom AI eksperimenta sačuvana je u datoteci ai_prompt.md.

Ovo pojašnjenje ne mijenja poslovna pravila niti rezultate prethodno izvršenih eksperimenata.
