
# Klase ekvivalencije – Flight Booking System

## 1. Uvod

Particioniranje ekvivalencije je tehnika testiranja kojom se ulazni domen dijeli na klase podataka za koje se očekuje ekvivalentno ponašanje sistema.

Za svaki ulazni parametar definisane su validne i nevalidne klase ekvivalencije i njihove reprezentativne vrijednosti.

## 2. Starost putnika (age)

| Oznaka | Klasa               | Reprezentativna vrijednost | Status    |
|--------|---------------------|----------------------------|-----------|
| A1     | Od 0 do 17 godina   | 15                         | Validna   |
| A2     | Od 18 do 120 godina | 25                         | Validna   |
| A3     | Manje od 0 godina   | -5                         | Nevalidna |
| A4     | Više od 120 godina  | 125                        | Nevalidna |

## 3. Klasa karte (ticket_class)

| Oznaka | Klasa            | Reprezentativna vrijednost | Status    |
|--------|------------------|----------------------------|-----------|
| T1     | Economy          | Economy                    | Validna   |
| T2     | Business         | Business                   | Validna   |
| T3     | Nepodržana klasa | First                      | Nevalidna |

## 4. Težina prtljaga (baggage_weight)

| Oznaka | Klasa               | Reprezentativna vrijednost | Status          |
|--------|---------------------|----------------------------|-----------------|
| B1     | Od 0 do 20 kg       | 10.0                       | Validna         |
| B2     | Više od 20 do 40 kg | 30.0                       | Uslovno validna |
| B3     | Manje od 0 kg       | -5.0                       | Nevalidna       |
| B4     | Više od 40 kg       | 45.0                       | Nevalidna       |

## 5. Članstvo u programu lojalnosti (is_member)

| Oznaka | Klasa                  | Reprezentativna vrijednost | Status    |
|--------|------------------------|----------------------------|-----------|
| M1     | Član programa          | True                       | Validna   |
| M2     | Nije član programa     | False                      | Validna   |
| M3     | Neispravan tip podatka | "yes"                      | Nevalidna |

## 6. Međuzavisnost parametara

Validnost težine prtljaga zavisi od klase karte.

| Težina prtljaga | Economy   | Business  |
|-----------------|-----------|-----------|
| 10.0 kg         | Validna   | Validna   |
| 30.0 kg         | Nevalidna | Validna   |
| -5.0 kg         | Nevalidna | Nevalidna |
| 45.0 kg         | Nevalidna | Nevalidna |

Konačna cijena karte zavisi od klase karte, starosti putnika i članstva u programu lojalnosti.

## 7. Pregled broja klasa

| Parametar       | Validne i uslovno validne | Nevalidne | Ukupno |
|-----------------|---------------------------|-----------|--------|
| Starost         | 2                         | 2         | 4      |
| Klasa karte     | 2                         | 1         | 3      |
| Težina prtljaga | 2                         | 2         | 4      |
| Članstvo        | 2                         | 1         | 3      |
| Ukupno          | 8                         | 6         | 14     |

## 8. Ograničenja početnog modela

Početni model obuhvata odabrane osnovne klase ekvivalencije radi kontrolisanja kombinatorne eksplozije.

Dodatni nevalidni tipovi podataka, null vrijednosti, prazni stringovi, specijalne numeričke vrijednosti i granični slučajevi predmet su dodatne analize.

Klasa B2 validna je isključivo u kombinaciji sa Business klasom karte.



## 9. Teorijski proračun broja testnih slučajeva

### Weak Normal

N = max(2, 2, 2, 2) = 2

### Strong Normal

N = 2 * 2 * 2 * 2 = 16

Zbog međuzavisnosti klase karte i težine prtljaga, četiri kombinacije nisu validne.

Broj stvarno validnih kombinacija: 16 - 4 = 12.

### Weak Robust

N = 2 + (2 + 1 + 2 + 1) = 8

Minimalni skup čine testovi WR01–WR08.

Dodatni test WR09 provjerava međuzavisnost klase Economy i težine prtljaga od 30 kg.

Prošireni skup: 8 + 1 = 9 testova.

### Strong Robust

N = 4 * 3 * 4 * 3 = 144

Validne rezervacije: 12.
Nevalidne rezervacije: 132.

## 10. Uporedni pregled

| Tehnika | Teorijski broj | Prilagođeni broj |
|---------|----------------|------------------|
| Weak Normal | 2 | 2 |
| Strong Normal | 16 | 12 |
| Weak Robust | 8 | 9 |
| Strong Robust | 144 | 144 |

Proračuni se odnose na početni model od 14 odabranih klasa ekvivalencije.
