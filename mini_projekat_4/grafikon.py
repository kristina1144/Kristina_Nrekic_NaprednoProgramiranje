from pathlib import Path
import platform
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from optimizacija import optimizacija
from skaliranje import skaliranje


def main():
    p, n, broj = optimizacija()
    vremena, veliki_broj = skaliranje()
    nazivi = ['Python', 'NumPy', 'Dask 1', 'Dask 2', 'Dask 4']
    ubrzanja = [vremena[0]/vremena[k] for k in (0, -1, 1, 2, 4)]
    fig, ax = plt.subplots(figsize=(8, 4))
    bars = ax.bar(nazivi, ubrzanja)
    ax.bar_label(bars, fmt='%.2fx')
    ax.set_ylabel('Ubrzanje u odnosu na Python (x)')
    ax.set_title('Detekcija entiteta – 4 miliona koordinata')
    ax.set_ylim(0, max(ubrzanja)*1.18)
    fig.tight_layout()
    fig.savefig('ubrzanje.png', dpi=160)
    plt.close(fig)
    redovi = '\n'.join(f'| {naziv} | {vremena[k]:.6f} | {vremena[0]/vremena[k]:.2f}x |' for naziv, k in zip(nazivi, (0,-1,1,2,4)))
    izvjestaj = f'''## Rezultati lokalnog mjerenja

Okruženje: {platform.platform()}, Python {platform.python_version()}.

Medijana tri izvršavanja; generisanje ulaza i profilisanje nijesu uračunati. Dask mjerenje uključuje izgradnju grafa i compute().

| Implementacija (1 milion) | Vrijeme (s) | Ubrzanje |
|---|---:|---:|
| Python | {p:.6f} | 1.00x |
| NumPy | {n:.6f} | {p/n:.2f}x |

Pronađeno entiteta: {broj}. Cilj od 5x: {'ispunjen' if p/n >= 5 else 'nije ispunjen'}.

| Implementacija (4 miliona) | Vrijeme (s) | Ubrzanje prema Pythonu |
|---|---:|---:|
{redovi}

Pronađeno entiteta: {veliki_broj}. Sve maske su identične.

![Grafik ubrzanja](ubrzanje.png)

## Zaključak

NumPy je ostvario {p/n:.2f}x ubrzanje na manjem skupu. Na većem skupu Dask sa četiri niti ostvaruje {vremena[1]/vremena[4]:.2f}x u odnosu na Dask sa jednom niti i {vremena[-1]/vremena[4]:.2f}x u odnosu na NumPy. Vrijednost ispod 1 znači usporenje. Dask ima dodatne troškove raspoređivanja poslova, pa više niti ne garantuje bolje performanse. Ovo je lokalna simulacija, ne mjerenje pravog Minecraft servera.
'''
    path = Path('README.md')
    osnova = path.read_text(encoding='utf-8').split('<!-- REZULTATI -->')[0]
    path.write_text(osnova + '<!-- REZULTATI -->\n\n' + izvjestaj, encoding='utf-8')
    print('README.md i ubrzanje.png su ažurirani.')


if __name__ == '__main__':
    main()
