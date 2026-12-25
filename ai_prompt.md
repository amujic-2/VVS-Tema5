# Promptovi korišteni u AI eksperimentu

## 1. Prvi prompt – Identifikacija klasa i generisanje testova
Na osnovu priložene funkcionalne specifikacije sistema Flight Booking System:

1. Identifikuj sve validne i nevalidne klase ekvivalencije za svaki ulazni parametar.
2. Identifikuj međuzavisnosti ulaznih parametara.
3. Prepoznaj potencijalne skrivene ili implicitne klase ekvivalencije i rubne slučajeve.
4. Generiši skup testnih slučajeva sa konkretnim ulaznim vrijednostima i očekivanim rezultatima.
5. Implementiraj generisane testne slučajeve kao parametrizovane Python Pytest testove koristeći @pytest.mark.parametrize.
6. Funkcija koja se testira je book_flight(age, ticket_class, baggage_weight, is_member) iz modula flight_booking.
7. Objasni korišteni pristup testiranju i navedi ukupan broj generisanih testnih slučajeva.

Testove generiši isključivo na osnovu funkcionalne specifikacije.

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


## 2. Drugi prompt – Generisanje kompletnog izvršivog koda

Pošalji mi kompletan izvršivi Python kod svih prethodno definisanih 70 testnih slučajeva, od TC01 do TC70, u jednom Python code blocku.

Nemoj mijenjati ulazne vrijednosti, očekivane rezultate, broj testova niti dodavati nove testove.

Koristi pytest.mark.parametrize i postojeću funkciju book_flight iz modula flight_booking.

Pošalji samo kompletan kod, bez dodatnih objašnjenja i bez skraćivanja.