# Minecraft – optimizacija detekcije entiteta

Mini projekat 4 iz Naprednog programiranja.

Ideja projekta je simulacija pronalaženja entiteta koji se nalaze unutar radijusa od 32 bloka od igrača na Minecraft serveru. Za testiranje se koriste nasumično generisane koordinate, a ne podaci pravog servera.

Početna implementacija koristi Python petlju. Profilisanjem pomoću cProfile-a utvrđeno je da se najveći dio vremena (2,328 s) troši unutar funkcije `detekcija_python`, zbog čega je optimizacija izvršena korišćenjem NumPy vektorizacije.

Za skaliranje je korišćen Dask, pri čemu je broj entiteta povećan sa jednog na četiri miliona, a obrada testirana sa jednom, dvije i četiri niti.

## Pokretanje

```bash
python -m pip install -r requirements.txt
python optimizacija.py
python skaliranje.py
python -m pytest -q
python grafikon.py
```

## Rezultati

Mjerenja su izvršena u Google Colab-u, koristeći medijanu tri izvršavanja za svaku implementaciju.

**1.000.000 entiteta**

| Implementacija | Vrijeme (s) | Ubrzanje |
|---|---:|---:|
| Python | 1.783944 | 1.00x |
| NumPy | 0.044079 | 40.47x |

Pronađeno je 8.038 entiteta.

**4.000.000 entiteta**

| Implementacija | Vrijeme (s) | Ubrzanje |
|---|---:|---:|
| Python | 8.575707 | 1.00x |
| NumPy | 0.174335 | 49.19x |
| Dask – 1 nit | 0.207703 | 41.29x |
| Dask – 2 niti | 0.156600 | 54.76x |
| Dask – 4 niti | 0.165448 | 51.83x |

Pronađeno je 32.562 entiteta. Sve implementacije dale su identične rezultate, a oba pytest testa uspješno su izvršena.

![Grafik ubrzanja](ubrzanje.png)

## Zaključak

Korišćenjem NumPy-ja ostvareno je ubrzanje od 40,47 puta, čime je ispunjen zahtjev zadatka. Na većem skupu podataka najbolje rezultate ostvario je Dask sa dvije niti, sa ubrzanjem od 54,76 puta u odnosu na Python.

Povećanje broja niti sa dvije na četiri u posljednjem mjerenju nije donijelo dodatno ubrzanje, što pokazuje da više računarskih resursa ne znači nužno bolje performanse.

## Korišćenje AI asistenta

ChatGPT je korišćen za implementaciju Python, NumPy i Dask funkcija, provjeru jednakosti rezultata i generisanje grafikona. Pomogao je i pri tumačenju dobijenih rezultata.


Sva prikazana mjerenja i testovi izvršeni su u Google Colab-u.