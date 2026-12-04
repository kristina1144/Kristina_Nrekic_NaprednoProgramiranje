import numpy as np
from optimizacija import detekcija_python, detekcija_numpy, generisi_podatke
from skaliranje import detekcija_dask


def test_granica():
    podaci = np.array([[0,64,0], [32,64,0], [33,64,0], [0,97,0], [32,65,0], [-32,64,0]])
    ocekivano = [True, True, False, False, False, True]
    np.testing.assert_array_equal(detekcija_python(podaci), ocekivano)
    np.testing.assert_array_equal(detekcija_numpy(podaci), ocekivano)
    np.testing.assert_array_equal(detekcija_dask(podaci, 2), ocekivano)


def test_iste_maske():
    podaci = generisi_podatke(10_000)
    rezultat = detekcija_python(podaci)
    np.testing.assert_array_equal(detekcija_numpy(podaci), rezultat)
    for radnici in (1, 2, 4):
        np.testing.assert_array_equal(detekcija_dask(podaci, radnici), rezultat)
