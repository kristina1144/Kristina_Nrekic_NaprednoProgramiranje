import cProfile
import pstats
from pathlib import Path
from statistics import median
from time import perf_counter

import numpy as np

IGRAC = (0, 64, 0)
RADIJUS = 32


def generisi_podatke(n):
    rng = np.random.default_rng(42)
    return rng.integers(-128, 129, size=(n, 3), dtype=np.int32) + np.array(IGRAC, dtype=np.int32)


def detekcija_python(entiteti, igrac=IGRAC, radijus=RADIJUS):
    rezultat = np.zeros(len(entiteti), dtype=bool)
    px, py, pz = igrac
    for i, (x, y, z) in enumerate(entiteti):
        dx, dy, dz = int(x) - px, int(y) - py, int(z) - pz
        rezultat[i] = dx * dx + dy * dy + dz * dz <= radijus * radijus
    return rezultat


def detekcija_numpy(entiteti, igrac=IGRAC, radijus=RADIJUS):
    razlika = entiteti - np.asarray(igrac, dtype=np.int64)
    return np.sum(razlika * razlika, axis=1) <= radijus * radijus


def izmjeri(funkcija, *args):
    vremena = []
    for _ in range(3):
        pocetak = perf_counter()
        rezultat = funkcija(*args)
        vremena.append(perf_counter() - pocetak)
    return median(vremena), rezultat


def optimizacija(n=1_000_000):
    entiteti = generisi_podatke(n)
    with cProfile.Profile() as profiler:
        detekcija_python(entiteti)
    with Path('profilisanje.txt').open('w', encoding='utf-8') as f:
        pstats.Stats(profiler, stream=f).sort_stats('cumulative').print_stats(10)
    t_python, a = izmjeri(detekcija_python, entiteti)
    t_numpy, b = izmjeri(detekcija_numpy, entiteti)
    np.testing.assert_array_equal(a, b)
    print(f'Python: {t_python:.6f} s | NumPy: {t_numpy:.6f} s')
    print(f'Ubrzanje: {t_python / t_numpy:.2f}x | Entiteti u radijusu: {a.sum()}')
    print('Isti entiteti: DA')
    return t_python, t_numpy, int(a.sum())


if __name__ == '__main__':
    optimizacija()
