import dask.array as da
import numpy as np

from optimizacija import IGRAC, RADIJUS, generisi_podatke, detekcija_python, detekcija_numpy, izmjeri


def detekcija_dask(entiteti, radnici, igrac=IGRAC, radijus=RADIJUS):
    podaci = da.from_array(entiteti, chunks=(250_000, 3))
    razlika = podaci - np.asarray(igrac, dtype=np.int64)
    maska = (razlika * razlika).sum(axis=1) <= radijus * radijus
    return maska.compute(scheduler='threads', num_workers=radnici)


def skaliranje(n=4_000_000):
    entiteti = generisi_podatke(n)
    t_python, referenca = izmjeri(detekcija_python, entiteti)
    t_numpy, rezultat = izmjeri(detekcija_numpy, entiteti)
    np.testing.assert_array_equal(referenca, rezultat)
    vremena = {0: t_python, -1: t_numpy}
    for radnici in (1, 2, 4):
        vrijeme, rezultat = izmjeri(detekcija_dask, entiteti, radnici)
        np.testing.assert_array_equal(referenca, rezultat)
        vremena[radnici] = vrijeme
        print(f'Dask ({radnici} niti): {vrijeme:.6f} s | prema Pythonu: {t_python/vrijeme:.2f}x | prema Dask 1: {vremena[1]/vrijeme:.2f}x')
    return vremena, int(referenca.sum())


if __name__ == '__main__':
    skaliranje()
