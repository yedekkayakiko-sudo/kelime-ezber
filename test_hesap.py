from hesap import ortalama

def test_coklu_sayilarin_ortalamasi():
    assert ortalama([10, 20, 30]) == 20

def test_bos_liste_ortalamasi():
    assert ortalama([]) == 0

def test_tek_sayinin_ortalamasi():
    assert ortalama([5]) == 5

def test_kesirli_ortalama():
    assert ortalama([1, 2]) == 1.5

def test_negatif_ve_pozitif_sayilarin_ortalamasi():
    assert ortalama([-3, 2, 7]) == 2