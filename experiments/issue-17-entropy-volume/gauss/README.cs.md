# Objem na cifru řetězového zlomku pro skoro každé reálné číslo

[Issue #17](https://github.com/Softici-cz/the-universe-knowing-itself/issues/17) · 20. prosince 2026 · numerický experiment s asistencí AI (Claude), bez nezávislé kontroly

**Pozor na záměnu.** Toto není konstanta $D_\ast\approx1{,}8577831757$ z poznámky 27. Ta je objem na křížení pro nezávislé bloky z $\{1,2\}$. Zde jde o objem na cifru pro cifry řetězového zlomku typického reálného čísla.

## Definice

Pro $x\in(0,1)$ s řetězovým zlomkem $[0;a_1,a_2,\ldots]$ a sudé $k$ nechť $T(a_1,\ldots,a_k)$ je objem svazku s monodromií $L^{a_1}R^{a_2}\cdots L^{a_{k-1}}R^{a_k}$, stejně jako v poznámce 27, jen bez omezení $a_i\in\{1,2\}$.

$$
V_G=\lim_{k\to\infty}\frac{T(a_1,\ldots,a_k)}{k}\qquad\text{pro skoro každé }x.
$$

## Výsledek

$$
V_G=1{,}8638584\pm0{,}0000009,\qquad \frac{\pi^3}{24\ln 2}=\frac{\pi\,\zeta(2)}{4\ln 2}=1{,}86385840\ldots
$$

| Úroveň stratifikace | Odhad | Jackknife chyba (8 dávek) |
|:--|--:|--:|
| trojice cifer, přesné Gaussovy váhy | 1,86386301 | 1,2e-5 |
| pětice | 1,86385788 | 3,3e-6 |
| sedmice | 1,86385838 | 6,5e-7 |

Pětice a sedmice berou podmíněné četnosti vnějších cifer z 1,2e10 vzorkovaných oken, což přidává asi 6e-7. Dřívější nezávislý běh se 6,2e7 bloky a jen trojicemi dal 1,863847 ± 0,000015.

**Hypotéza.** $V_G=\pi^3/(24\ln 2)$. Shoda na sedm platných cifer ji nedokazuje. Ekvivalentní tvary:

- $T\sim\frac{\pi}{4}\log\lambda$ pro typickou monodromii s dilatací $\lambda$; na cifru je $\log\lambda=\pi^2/(6\ln 2)$ podle Lévyho,
- $\log\det_\Gamma M\sim\frac{1}{24}\log\lambda$ ve značení §7 poznámky 27,
- $\mathrm{vol}(S^3\setminus K(p/q))\sim\pi\ln q$ pro typický dvoumůstkový článek, tedy polovina meze $2\pi\log\det$.

**Možné vysvětlení, neověřený náčrt.** $\pi/4=(\pi^2/12)/(\pi/3)$ je poměr Weilova–Peterssonova objemu $\mathcal M_{1,1}$ k hyperbolické ploše modulární plochy. Cesta: variační formule pro renormalizovaný objem (Krasnov–Schlenker) dává rychlost růstu objemu jako párování Schwarzovy derivace na hranici Bersova řezu s Teichmüllerovým směrem. Průměr přes směry je podle věty o střední hodnotě derivace Bersova vnoření v počátku, tedy Weilova–Peterssonova norma. Průměr přes modulární plochu dá poměr obou ploch. Konstanty v náčrtu nejsou prověřeny. Pokud sedí, $V_G$ není nová konstanta, ale důsledek hodnoty $\pi^2/12$.

## Kontroly

**Řešič proti SnapPy.** Na náhodných slovech s ciframi do 30 a délkou 4 až 16 se objem svazku `b++L..R..` ze SnapPy shoduje s řešičem na 1e-13 až 1e-12. Například $(3,1,1,1,4,1,14,3,30,3,2,5,19,2)$ dává 29,741450941 oběma způsoby.

**Přenos na články.** Pro článek $[a_1+1,a_2,\ldots,a_k+1]$ je rozdíl $\mathrm{vol}-2T(a)$ omezený a nezávisí na délce.

| $k$ | Vzorků | Průměr $\mathrm{vol}-2T$ | Minimum | Maximum | Průměr vol | Průměr $\pi\ln q$ |
|--:|--:|--:|--:|--:|--:|--:|
| 20 | 150 | −9,060 | −13,943 | −5,929 | 65,00 | 74,35 |
| 40 | 80 | −9,050 | −13,858 | −5,889 | 140,71 | 147,46 |

Přírůstek objemu ku přírůstku $\pi\ln q$ mezi oběma řádky je 1,036 ± 0,014. Cifry jsou v tomto testu oříznuty na 60, což samo dává očekávaný poměr asi 1,02. U 19 a 40 vzorků našlo SnapPy jen řešení se záporně orientovanými čtyřstěny; jejich objemy se od ostatních neliší.

**Ořez délky bloku.** Hlavní výpočet ořezává bloky na 1000. Na stejných cifrách dává ořez 64 hodnotu o 6,1e-5 nižší a ořez 250 o 1,1e-6 nižší než ořez 1000.

## Rozptyl

Pro součty přes okna $m$ bloků, 2,4e7 bloků ve dvou bězích:

| $m$ | $\mathrm{Var}(T)/m$ | $\mathrm{Var}(\log\lambda)/m$ | $\mathrm{Cov}/m$ |
|--:|--:|--:|--:|
| 500 | 0,753 a 0,761 | 3,43 a 3,47 | 1,310 a 1,322 |
| 2000 | 0,778 a 0,757 | 3,54 a 3,48 | 1,364 a 1,323 |
| 5000 | 0,776 a 0,783 | 3,55 a 3,68 | 1,369 a 1,394 |
| 20000 | 0,777 a 0,776 | 3,34 a 3,65 | 1,315 a 1,389 |

Odhad $\sigma_T^2\approx0{,}775\pm0{,}01$ na cifru, korelace objemu s $\log\lambda$ asi 0,82. Dvě až tři cifry nestačí na hledání uzavřeného tvaru.

## Metoda

- Blok délky $a$ má jednu pantovou a $a-1$ nepantových vrstev, úhly podle Guéritauda jako v §2 poznámky 27. Proměnné $t=\pi/2-v$ kvůli podmíněnosti u dlouhých bloků. Newtonova metoda s pětidiagonálním rozkladem.
- Cifry se losují přesně: $\Pr(a\ge k\mid y)=(1+y)/(k+y)$ a $y'=1/(a+y)$.
- Odhad: přesné Gaussovy míry tříd $(a_{i-1},a_i,a_{i+1})$ s limity 8, 24, 8. Uvnitř nich třídy sedmic s limity 3, 4, 8, 24, 8, 4, 3 vážené četnostmi z čistě ciferné simulace.

## Reprodukce

Dvě jádra, asi 25 minut. Potřebuje `gcc`, `numpy`, `mpmath`, pro kontroly `snappy`.

```
gcc -O3 -march=native -o gv gauss_volume.c -lm
./gv word 3 1                          # 2.989120282929 (m023)
./gv 7000000 1000 31 w31 4 &  ./gv 7000000 1000 32 w32 4 & wait
./gv digits 6e9 41 d41.big &  ./gv digits 6e9 42 d42.big & wait
python3 gauss_weights.py
python3 gauss_estimate.py
./gv var 12000000 1000 51
python3 snappy_check.py bundle 1 3
python3 snappy_check.py link 3 20 150
```

## Otevřené

1. Dotáhnout konstanty v náčrtu nebo najít výsledek v literatuře.
2. Deterministický výpočet na 10 a více cifer.
3. Test $\pi\ln q$ bez ořezu cifer.
