
# Rezultati eksperimentalnog testiranja

## 1. Početno stanje sistema

| Metrika | Weak Robust | Strong Robust | AI |
|---------|-------------|---------------|----|
| Broj testova | 9 | 144 | 70 |
| Uspješni testovi | 9 | 144 | 70 |
| Neuspješni testovi | 0 | 0 | 0 |
| Vrijeme izvršavanja | 0.12 s | 0.43 s | 0.32 s |
| Otkriveni defekti | 0 | 0 | 0 |

## 2. Defekt D01 - Pogrešan popust za djecu

Opis: Popust za djecu namjerno je promijenjen sa 20% na 15%.

| Metrika | Weak Robust | Strong Robust | AI |
|---------|-------------|---------------|----|
| Broj testova | 9 | 144 | 70 |
| Uspješni testovi | 8 | 138 | 62 |
| Neuspješni testovi | 1 | 6 | 8 |
| Vrijeme izvršavanja | 0.23 s | 0.59 s | 0.57 s |
| Otkriveni defekti | 1 | 1 | 1 |

### Analiza

Sva tri pristupa uspješno su otkrila defekt D01.

Weak Robust otkrio je defekt pomoću jednog testa, Strong Robust pomoću šest testova, a AI-generisani skup pomoću osam testova.

Veći broj neuspješnih testova ne predstavlja veći broj različitih defekata.

AI-generisani skup obuhvatio je više različitih vrijednosti starosti djece, dok je Strong Robust obuhvatio više kombinacija ulaznih parametara.

Weak Robust pokazao se dovoljnim za otkrivanje ovog jednostavnog defekta uz znatno manji broj testnih slučajeva.

Defekt je namjerno uveden u eksperimentalne svrhe.



## 3. Defekt D02 - Pogrešna granica starosti

Opis: Operator < zamijenjen je operatorom <= prilikom provjere prava na starosni popust.

Putnici koji imaju tačno 18 godina pogrešno ostvaruju popust od 20%.

| Metrika | Weak Robust | Strong Robust | AI |
|---------|-------------|---------------|----|
| Broj testova | 9 | 144 | 70 |
| Uspješni testovi | 9 | 144 | 69 |
| Neuspješni testovi | 0 | 0 | 1 |
| Vrijeme izvršavanja | 0.05 s | 0.51 s | 0.28 s |
| Otkriveni defekti | 0 | 0 | 1 |

### Analiza

Defekt D02 otkriven je isključivo pomoću AI-generisanog testnog skupa.

Weak Robust i Strong Robust koriste reprezentativne vrijednosti starosti 15, 25, -5 i 125 godina.

Nijedan od ova dva skupa ne obuhvata graničnu vrijednost od 18 godina.

AI-generisani test TC13 provjerava upravo tu vrijednost.

Očekivana cijena: 100 EUR.
Dobijena cijena: 80 EUR.

Eksperiment pokazuje značaj analize graničnih vrijednosti i dokazuje da veći broj testnih slučajeva ne garantuje otkrivanje svih vrsta defekata.

Defekt je namjerno uveden u eksperimentalne svrhe.



## 4. Defekt D03 - Prihvatanje NaN vrijednosti

Opis: Uklonjena je provjera konačnosti težine prtljaga pomoću funkcije math.isfinite().

Sistem zbog toga pogrešno prihvata NaN vrijednost.

| Metrika | Weak Robust | Strong Robust | AI |
|---------|-------------|---------------|----|
| Broj testova | 9 | 144 | 70 |
| Uspješni testovi | 9 | 144 | 69 |
| Neuspješni testovi | 0 | 0 | 1 |
| Vrijeme izvršavanja | 0.05 s | 0.50 s | 0.40 s |
| Otkriveni defekti | 0 | 0 | 1 |

### Analiza

Defekt D03 otkriven je isključivo pomoću AI-generisanog testnog skupa.

Weak Robust i Strong Robust koriste reprezentativne vrijednosti težine prtljaga 10.0, 30.0, -5.0 i 45.0.

NaN vrijednost nije obuhvaćena početnim modelom klasa ekvivalencije.

AI je prepoznao NaN kao skrivenu domenu i generisao testni slučaj TC50.

Očekivani rezultat: ValueError.
Dobijeni rezultat: rezervacija je prihvaćena.

Pytest poruka: DID NOT RAISE ValueError.

Eksperiment pokazuje prednost AI pristupa u identifikaciji specifičnih numeričkih vrijednosti i skrivenih domena programskog jezika Python.

Defekt je namjerno uveden u eksperimentalne svrhe.



## 5. Defekt D04 - Pogrešan popust za odrasle članove Business klase

Opis: Odraslim članovima programa lojalnosti koji rezervišu Business kartu dodjeljuje se popust od 5% umjesto propisanih 10%.

| Metrika | Weak Robust | Strong Robust | AI |
|---------|-------------|---------------|----|
| Broj testova | 9 | 144 | 70 |
| Uspješni testovi | 9 | 142 | 69 |
| Neuspješni testovi | 0 | 2 | 1 |
| Vrijeme izvršavanja | 0.05 s | 0.70 s | 0.39 s |
| Otkriveni defekti | 0 | 1 | 1 |

### Analiza

Defekt D04 otkriven je pomoću Strong Robust i AI-generisanog testnog skupa.

Weak Robust nije otkrio defekt jer ne sadrži kombinaciju odraslog putnika, Business klase i aktivnog članstva u programu lojalnosti.

Strong Robust otkrio je defekt testnim slučajevima SR049 i SR052, dok ga je AI otkrio testom TC07.

Očekivana cijena: 225 EUR.
Dobijena cijena: 237.50 EUR.

Eksperiment pokazuje značaj kombinatornog testiranja i prednost Strong Robust pristupa u odnosu na Weak Robust pri otkrivanju interakcijskih defekata.

Defekt je namjerno uveden u eksperimentalne svrhe.



## 6. Defekt D05 - Interakcija više nevalidnih parametara

Opis: Sistem pogrešno prihvata rezervaciju kada putnik ima više od 120 godina, rezerviše Business kartu i unese negativnu težinu prtljaga.

| Metrika | Weak Robust | Strong Robust | AI |
|---------|-------------|---------------|----|
| Broj testova | 9 | 144 | 70 |
| Uspješni testovi | 9 | 141 | 70 |
| Neuspješni testovi | 0 | 3 | 0 |
| Vrijeme izvršavanja | 0.06 s | 0.65 s | 0.17 s |
| Otkriveni defekti | 0 | 1 | 0 |

### Analiza

Defekt D05 otkriven je isključivo pomoću Strong Robust testnog skupa.

Defekt su otkrili testni slučajevi SR127, SR128 i SR129.

Weak Robust nije otkrio defekt jer testira pojedinačne nevalidne ulaze, a ne sve njihove međusobne kombinacije.

AI je identifikovao mogućnost interakcije više nevalidnih parametara, ali nije generisao kombinacije koje aktiviraju ovaj defekt.

Očekivani rezultat: ValueError.
Dobijeni rezultat: rezervacija je prihvaćena.

Pytest poruka: DID NOT RAISE ValueError.

Eksperiment pokazuje prednost sistematskog kombinatornog testiranja pri otkrivanju defekata koji nastaju interakcijom više nevalidnih ulaza.

Defekt je namjerno konstruisan u eksperimentalne svrhe nakon definisanja testnih skupova.



## 7. Konačna komparativna analiza

### 7.1. Matrica otkrivanja defekata

| Defekt | Weak Robust | Strong Robust | AI |
|--------|-------------|---------------|----|
| D01 | Da | Da | Da |
| D02 | Ne | Ne | Da |
| D03 | Ne | Ne | Da |
| D04 | Ne | Da | Da |
| D05 | Ne | Da | Ne |
| Ukupno | 1/5 | 3/5 | 4/5 |
| Stopa otkrivanja | 20% | 60% | 80% |

### 7.2. Vrijeme izvršavanja

| Eksperiment | Weak Robust | Strong Robust | AI |
|-------------|-------------|---------------|----|
| Početno stanje | 0.12 s | 0.43 s | 0.32 s |
| D01 | 0.23 s | 0.59 s | 0.57 s |
| D02 | 0.05 s | 0.51 s | 0.28 s |
| D03 | 0.05 s | 0.50 s | 0.40 s |
| D04 | 0.05 s | 0.70 s | 0.39 s |
| D05 | 0.06 s | 0.65 s | 0.17 s |

### 7.3. Prednosti i nedostaci pristupa

Weak Robust:

- Najmanji broj testnih slučajeva.
- Najkraće zabilježeno vrijeme izvršavanja.
- Pogodan za osnovno testiranje validnih i pojedinačnih nevalidnih klasa.
- Ograničena sposobnost otkrivanja interakcijskih defekata.

Strong Robust:

- Sistematsko pokrivanje svih kombinacija odabranih reprezentativnih vrijednosti.
- Uspješno otkrivanje interakcijskih defekata.
- Najveći broj testnih slučajeva.
- Ne garantuje otkrivanje grešaka u domenama koje nisu obuhvaćene početnim modelom.

AI-generisani testovi:

- Uspješna identifikacija skrivenih domena.
- Dobro pokrivanje graničnih vrijednosti.
- Otkrivanje četiri od pet simuliranih defekata.
- Nepotpuna kombinatorna pokrivenost.
- Potreba za provjerom generisanog koda.

### 7.4. Ograničenja istraživanja

Istraživanje je provedeno nad jednim edukativnim softverskim modulom i pet namjerno uvedenih defekata.

Defekti su odabrani nakon definisanja testnih skupova radi demonstracije njihovih različitih mogućnosti i ograničenja.

Klase i testni vektori izvedeni su i ručno iz specifikacije i upoređeni s implementacijom.
Odvojeni AI testni skup generisan je u nezavisnom privremenom razgovoru na osnovu specifikacije.

Zabilježena vremena predstavljaju pojedinačna izvršavanja, a ne prosjek ponovljenih mjerenja.

Dobijeni rezultati ne dokazuju opštu superiornost jednog pristupa nad drugim.

### 7.5. Zaključak

Rezultati pokazuju da nijedan pojedinačni pristup nije otkrio svih pet simuliranih defekata.

Strong Robust pokazao je prednost pri otkrivanju interakcijskih defekata, dok je AI bio uspješniji u identifikaciji skrivenih domena i graničnih vrijednosti.

Kombinovanjem Strong Robust i AI-generisanih testova otkriveno je svih pet simuliranih defekata.

Preporučuje se kombinovanje sistematskih tehnika testiranja sa AI-potpomognutom identifikacijom dodatnih klasa i rubnih slučajeva.



## 8. Završna verifikacija sistema

Nakon završetka svih pet eksperimenata vraćena je originalna verzija sistema bez namjerno uvedenih defekata.

Izvršena su sva tri testna skupa istovremeno.

| Metrika | Rezultat |
|---------|----------|
| Weak Robust testovi | 9 |
| Strong Robust testovi | 144 |
| AI-generisani testovi | 70 |
| Ukupan broj testova | 223 |
| Uspješni testovi | 223 |
| Neuspješni testovi | 0 |
| Vrijeme izvršavanja | 0.66 s |
| Prolaznost | 100% |

Svi testovi uspješno su izvršeni, čime je potvrđeno da su namjerno uvedeni defekti uklonjeni i da sistem zadovoljava zahtjeve obuhvaćene testnim slučajevima.



## 9. Dodatna završna verifikacija

Prilikom završne pripreme projekta ponovo su izvršena sva tri testna skupa.

| Metrika | Rezultat |
|---------|----------|
| Ukupan broj testova | 223 |
| Uspješni testovi | 223 |
| Neuspješni testovi | 0 |
| Vrijeme izvršavanja | 0.77 s |

Kompletan log izvršavanja sačuvan je u datoteci test_results.txt.

Ovo izvršavanje predstavlja dodatnu provjeru ispravnosti sistema i ne mijenja prethodno zabilježene rezultate eksperimenata.
