
# VVS – Tema 5

## Sistematsko particioniranje ekvivalencije
(Weak vs. Strong) i AI detekcija skrivenih domena

### 1. Opis projekta

Projekat je realizovan u okviru predmeta
Verifikacija i validacija softvera.

Cilj projekta je istraživanje i poređenje
sistematskih tehnika particioniranja ekvivalencije
sa testnim slučajevima generisanim pomoću AI alata.

### 2. Sistem pod testom (SUT)

Flight Booking System predstavlja jednostavan
softverski modul za validaciju rezervacija
avionskih karata i izračunavanje konačne cijene.

Sistem koristi četiri ulazna parametra:

- Starost putnika
- Klasa karte
- Težina prtljaga
- Članstvo u programu lojalnosti

### 3. Korištene tehnologije

- Python 3.14.11
- Pytest 9.2.0
- Visual Studio Code
- Git i GitHub
- ChatGPT

### 4. Tehnike testiranja

Teorijski su analizirane četiri tehnike:

- Weak Normal
- Strong Normal
- Weak Robust
- Strong Robust

Praktično su implementirana tri testna skupa:

| Testni skup | Broj testova |
|-------------|--------------|
| Weak Robust (prošireni) | 9 |
| Strong Robust | 144 |
| AI-generisani testovi | 70 |
| Ukupno | 223 |

### 5. Instalacija i pokretanje

Potrebno je imati instaliran Python.

Kreiranje virtualnog okruženja:

    python -m venv .venv

Aktiviranje virtualnog okruženja na Windowsu:

    .venv\Scripts\activate

Instalacija potrebnih biblioteka:

    python -m pip install -r requirements.txt

Pokretanje svih testova:

    python -m pytest tests/ -v

Pokretanje pojedinačnih testnih skupova:

    python -m pytest tests/test_weak_robust.py -v

    python -m pytest tests/test_strong_robust.py -v

    python -m pytest tests/test_ai_generated.py -v

### 6. Rezultati istraživanja

Tokom istraživanja pojedinačno je simulirano
pet različitih softverskih defekata.

| Defekt | Weak Robust | Strong Robust | AI |
|--------|-------------|---------------|----|
| D01 - Pogrešan popust | Da | Da | Da |
| D02 - Granica starosti | Ne | Ne | Da |
| D03 - NaN vrijednost | Ne | Ne | Da |
| D04 - Business popust | Ne | Da | Da |
| D05 - Nevalidne kombinacije | Ne | Da | Ne |
| Ukupno otkriveno | 1/5 | 3/5 | 4/5 |
| Stopa otkrivanja | 20% | 60% | 80% |

Kombinovanjem Strong Robust i AI-generisanih
testova otkriveno je svih pet simuliranih defekata.

### 7. Završna verifikacija

Nakon uklanjanja namjerno uvedenih defekata
ponovo su izvršena sva tri testna skupa.

- Ukupan broj testova: 223
- Uspješni testovi: 223
- Neuspješni testovi: 0
- Vrijeme izvršavanja: 0.66 sekundi

### 8. Dokumentacija

- specification.md - Funkcionalna specifikacija
- equivalence_classes.md - Klase ekvivalencije i proračuni
- ai_prompt.md - Promptovi korišteni u AI eksperimentu
- ai_response.md - Originalni odgovori AI alata
- experiment_results.md - Rezultati eksperimenata
- defects.md - Opis i reprodukcija simuliranih defekata
- screenshots/ - Dokazi o izvršavanju testova

### 9. Ograničenja istraživanja

Klase i testni vektori izvedeni su ručno iz
specifikacije i upoređeni s implementacijom.

Poseban AI testni skup generisan je u nezavisnom
razgovoru na osnovu funkcionalne specifikacije.

Defekti su namjerno konstruisani nakon izrade
testnih skupova radi demonstracije prednosti
i ograničenja pojedinačnih pristupa.

Rezultati se odnose na konkretni edukativni
sistem i ne predstavljaju dokaz opšte
superiornosti jednog pristupa nad drugim.

### 10. Zaključak

Strong Robust pristup pokazao je prednost
u otkrivanju interakcijskih defekata.

AI pristup pokazao je prednost u identifikaciji
skrivenih domena i graničnih vrijednosti.

Kombinovanje sistematskog testiranja i AI
pristupa omogućilo je otkrivanje svih pet
simuliranih defekata.
