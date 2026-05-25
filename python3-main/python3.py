#--------------------------
'''
Feladat: Téglalap osztály definiálása. 
[Objektumorientált programozás]
Hozz létre egy osztályt Teglalap néven.
A Teglalap osztály lehetővé teszi a téglalap oldalhosszúságainak tárolását.
A Teglalap osztály rendelkezik egy kerulet() nevü metódussal, 
    amely az osztály segítségével létrehozott objektum metódusaként 
        visszaadja az adott objektum kerületét.
A Teglalap osztály rendelkezik egy terulet() nevü metódussal, 
    amely az osztály segítségével létrehozott objektum metódusaként 
        visszaadja az adott objektum területét.
'''
class Teglalap:

    def __init__(self , a, b):
        self.a = a
        self.b = b

    def kerulet(self):
        return 2 *(self.a + self.b)
    
    def terulet(self):
        return self.a * self.b
    


#--------------------------
'''
Feladat: Hárommal osztható számok a szövegfájlban.
Írj egy függvényt harommal_oszthato_szamok_a_fajlban néven, amely visszatér a szövegfájlban levő hárommal osztható számok listájával.
A függvény bemenő paramétere a fájl neve.
'''
def harommal_oszthato_szamok_a_fajlban(fname):
    with open(fname, "r", encoding="utf-8")as f:
        return [int(x)for x in f.read().split() if int(x)%3==0]


#--------------------------
'''
Feladat: Első karakter a szövegfájlban
Írj egy függvényt elso_karakter_a_fajlban néven, amely visszatér egy szövegfájl első karakterével.
A függvény bemenő paramétere a fájl neve.
'''
def elso_karakter_a_fajlban(fname):
    with open(fname, "r", encoding="utf-8") as f:
        return f.read(1)


#--------------------------
'''
A leggyakoribb_karakter(fname) függvény
paraméterként egy fájlnevet kap és
visszatér a  fájlban leggyakrabban előforduló karakterrel.
'''
from collections import Counter
def leggyakoribb_karakter(fname):
    with open(fname, "r", encoding="utf-8")as f:
        return Counter(f.read()).most_common(1)[0][0]


#--------------------------
'''
Feladat: Leggyakoribb szám a szövegfájlban.
Írj egy függvényt leggyakoribb_szam_a_fajlban néven, amely visszatér a szövegfájlban levő leggyakoribb számmal.
A függvény bemenő paramétere a fájl neve.
'''
from collections import Counter
def leggyakoribb_szam_a_fajlban(fname):
    with open(fname, "r",encoding="utf-8")as f:
        szamok = [int(x)for x in f.read().split()]
        return Counter(szamok).most_common(1)[0][0]



#--------------------------
'''
Feladat: Számok összege egy szövegfájlban.
Írj egy függvényt szamok_osszege_a_fajlban néven amely visszatér egy szövegfájlban levő számok összegével.
A függvény bemenő paramétere a fájl neve.
'''
def szamok_osszege_a_fajlban(fname):
    with open(fname, "r", encoding="utf-8")as f:
        return sum(int(x)for x in f.read().split())


#--------------------------
'''
Feladat: Páros számok száma egy szövegfájlban.
Írj egy függvényt paros_szamok_szama_a_fajlban néven, amely visszatér egy szövegfájlban levő páros számok számával.
A függvény bemenő paramétere a fájl neve.
'''
def paros_szamok_szama_a_fajlban(fname):
    with open (fname, "r", encoding="utf-8")as f:
        return sum(1 for x in f.read().split()if int(x)%2==0)


#--------------------------
'''
Feladat: Neggyel osztható számok a szövegfájlban.
A neggyel_oszthato_szamok_a_fajlban függvény
egy függvényt neggyel_oszthato_szamok_a_fajlban néven, amely visszatér a szövegfájlban levő neggyel osztható számok listájával.
A függvény bemenő paramétere a fájl neve.
'''
def neggyel_oszthato_szamok_a_fajlban(fname):
    with open (fname, "r", encoding="utf-8")as f:
        return [int(x) for x in f.read().split() if int(x)% 4==0]


#--------------------------
'''
Feladat: Negatív számok száma egy szövegfájlban.
Írj egy függvényt negativ_szamok_szama_a_fajlban néven, amely visszatér egy szövegfájlban levő negativ számok számával.
A függvény bemenő paramétere a fájl neve.
'''
def negativ_szamok_szama_a_fajlban(fname):
    with open (fname, "r", encoding="utf-8")as f:
        return sum(1 for x in f.read().split() if int(x) < 0)


#--------------------------
'''
Feladat: Páratlan számok száma egy szövegfájlban.
Írj egy függvényt paratlan_szamok_szama_a_fajlban néven, amely visszatér egy szövegfájlban levő páratlan számok számával.
A függvény bemenő paramétere a fájl neve.
'''
def paratlan_szamok_szama_a_fajlban(fname):
    with open (fname, "r", encoding="utf-8")as f:
        return sum(1 for x in f.read().split() if int(x)% 2 != 0)


#--------------------------
'''
Feladat: Legnagyobb szám egy szövegfájlban.
Írj egy függvényt legnagyobb_szam_a_fajlban néven, amely visszatér egy szövegfájlban levő legnagyobb számmal.
A függvény bemenő paramétere a fájl neve.
'''
def legnagyobb_szam_a_fajlban(fname):
    with open(fname, "r", encoding="utf-8")as f:
        return max(int(x)for x in f.read().split())


#--------------------------
'''
Feladat: Legkisebb szám egy szövegfájlban.
Írj egy függvényt legkisebb_szam_a_fajlban néven, amely visszatér egy szövegfájlban levő lekisebb számmal.
A függvény bemenő paramétere a fájl neve.
'''
def legkisebb_szam_a_fajlban(fname):
    with open (fname, "r", encoding="utf-8")as f:
        return min(int(x) for x in f.read().split())


#--------------------------
'''
A karakterek_szama nevű függvény
paraméterként egy fájlnevet kap és
visszatér a fájlban levő karakterek számával. 
('\n karakterekkel együtt')
'''
def karakterek_szama(fname):
    with open(fname, "r", encoding="utf-8")as f:
        return len(f.read())

#--------------------------
'''
A sorok_szama nevű függvény
paraméterként egy fájlnevet kap és
visszatér a fájlban levő sorok számával.
'''
def sorok_szama(fname):
    with open (fname, "r", encoding="utf-8")as f:
        return len(f.readlines())


#--------------------------
'''
Feladat: Páratlanok egy szövegfájlból.
Írj egy függvényt paratlanok_a_fajlbol néven, amely visszatér a szövegfájlban levő páratlan számokkal mint listával.
A függvény bemenő paramétere a fájl neve.
'''
def paratlanok_a_fajlbol(fname):
    with open (fname, "r", encoding="utf-8")as f:
        return [int(x) for x in f.read().split() if int(x)%2 !=0 ]


#--------------------------
'''
Feladat: String fájlba írása
A string_fajlba nevű függvény az első paraméterként kapott sztringet fájlba írja.
A fájl nevét második paraméterként kapja meg a függvény.
'''
def string_fajlba(szoveg,fname):
    with open (fname, "w", encoding="utf-8")as f:
        f.write(szoveg)
        


#--------------------------
'''
A leghosszabb_sor_hossza(fname) függvény
paraméterként egy fájlnevet kap és
visszatér a  fájlban levő leghosszabb sor hosszával.
'''
def leghosszabb_sor_hossza(fname):
    with open (fname, encoding="utf-8")as f:
        return max(len(sor)for sor in f)



#--------------------------
'''
Feladat: Párosok egy szövegfájlból.
Írj egy függvényt parosok_a_fajlbol néven, amely visszatér a szövegfájlban levő páros számokkal mint listával.
A függvény bemenő paramétere a fájl neve.
'''
def parosok_a_fajlbol(fname):
    with open (fname, "r", encoding="utf-8")as f:
        return [int(x) for x in f.read().split()if int(x)%2==0] 


#--------------------------
'''
Feladat: Pozitív számok száma egy szövegfájlban.
Írj egy függvényt pozitiv_szamok_szama_a_fajlban néven, amely visszatér egy szövegfájlban levő pozitiv számok számával.
A függvény bemenő paramétere a fájl neve.
'''
def pozitiv_szamok_szama_a_fajlban(fname):
    with open(fname, "r",encoding="utf-8")as f:
        return sum(1 for x in f.read().split()if int(x) > 0)


#--------------------------
'''
Az r_betuk_szama nevű függvény
paraméterként egy fájlnevet kap és
visszatér a fájlban levő 'r' betük számával.
'''
def r_betuk_szama(fname):
    with open(fname, "r", encoding="utf-8")as f:
        return f.read().count('r')


#--------------------------
'''
A lorem_szavak_szama nevű függvény 
paraméterként egy fájlnevet kap és
visszatér a  fájlban levő "lorem" szavak számával.
'''
import re

def lorem_szavak_szama(fname):
    with open(fname, encoding="utf-8") as f:
        szoveg = f.read().lower()
        return len(re.findall(r"lorem", szoveg))



#--------------------------
'''
Feladat: Kocka osztály definiálása. 
[Objektumorientált programozás]
Hozz létre egy osztályt Kocka néven.
A Kocka osztály lehetővé teszi a kocka oldalhosszúságának tárolását.
A Kocka osztály rendelkezik egy tefogat() nevü metódussal, 
    amely az osztály segítségével létrehozott objektum metódusaként 
        visszaadja az adott objektum térfogatát.
A Kocka osztály rendelkezik egy felszin() nevü metódussal, 
    amely az osztály segítségével létrehozott objektum metódusaként 
    visszaadja az adott objektum felszínét.
'''
class Kocka:

    def __init__(self,a):
        self.a = a

    def terfogat(self):
        return self.a **3
    
    def felszin(self):
        return 6* self.a**2 


#--------------------------
'''
Feladat: Utolsó karakter a szövegfájlban
Írj egy függvényt utolso_karakter_a_fajlban néven, amely visszatér egy szövegfájl utolsó karakterével.
A függvény bemenő paramétere a fájl neve.
'''
def utolso_karakter_a_fajlban(fname):
    with open (fname, "r", encoding="utf-8")as f:
        return f.read()[-1]


#--------------------------
'''
A szavak_szama nevű függvény
paraméterként egy fájlnevet kap és
visszatér a fájlban levő szavak számával.
'''
def szavak_szama(fname):
    with open(fname, "r", encoding="utf-8")as f:
        return len(f.read().split())



#--------------------------
'''
Feladat: Négyzet osztály definiálása. 
[Objektumorientált programozás]
Hozz létre egy osztályt Negyzet néven.
A Negyzet osztály lehetővé teszi a negyzet oldalhosszúságának tárolását.
A Negyzet osztály rendelkezik egy kerulet() nevü metódussal, 
    amely az osztály segítségével létrehozott objektum metódusaként 
        visszaadja az adott objektum kerületét.
A Negyzet osztály rendelkezik egy terulet() nevü metódussal, 
    amely az osztály segítségével létrehozott objektum metódusaként 
        visszaadja az adott objektum területét.
'''
class Negyzet:

    def __init__(self, a):
        self.a= a

    def kerulet(self):
        return self.a * 4
    
    def terulet(self):
        return self.a **2


#--------------------------
'''
Feladat: Számtani sorozat fájlba írása
Készíts függvényt szaz_szam_fajlba néven, amely 1-tól 100-ig egyesével kiírja a számokat egy fájlba.
Minden szám kerüljön új sorba.
A fájl nevét paraméterként kapja meg a függvény.
'''
def szaz_szam_fajlba(fname):
    with open(fname, "w", encoding="utf-8")as f:
        for i in range(1,101):
            f.write(str(i)+"\n")


#--------------------------
'''
Feladat: Számok átlaga egy szövegfájlban.
Írj egy függvényt szamok_atlaga_a_fajlban néven, amely visszatér egy szövegfájlban levő számok átlagával.
A függvény bemenő paramétere a fájl neve.
'''
def szamok_atlaga_a_fajlban(fname):
    with open (fname, "r", encoding="utf-8")as f:
        szamok = [int(x)for x in f.read().split()]
        return sum(szamok) / len(szamok) if szamok else 0


#--------------------------
'''
Feladat: Negatívok egy szövegfájlból.
Írj egy függvényt negativok_a_fajlbol néven, amely visszatér a szövegfájlban levő negativ számokkal mint listával.
A függvény bemenő paramétere a fájl neve.
'''
def negativok_a_fajlbol(fname):
    with open (fname, "r", encoding="utf-8")as f:
        return [int(x) for x in f.read().split() if int(x) < 0]


#--------------------------
'''
Feladat: Pozitívok egy szövegfájlból.
Írj egy függvényt pozitiv_a_fajlbol néven, amely visszatér a szövegfájlban levő pozitiv számokkal mint listával.
A függvény bemenő paramétere a fájl neve.
'''
def pozitiv_a_fajlbol(fname):
    with open (fname, "r", encoding="utf-8")as f:
        return [int(x) for x in f.read().split() if int(x)> 0]


#======================================================================================================================C:\Users\trieu\OneDrive\Asztali gép\Programozás\2026\python 1 2 3 gyakorlas\python3-main