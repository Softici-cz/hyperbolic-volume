# Rozptylové konstanty objemu pro Gaussovy cifry

[English](VARIANCE.md) · **Česky** · [Experiment](README.cs.md) · [Přehled projektu](../../../README.cs.md)

21. prosince 2026 · numerický odhad s asistencí AI (Claude), bez nezávislé kontroly

Navazuje na [README](README.cs.md). Nahrazuje hrubý odhad $\sigma_T^2\approx0{,}775\pm0{,}01$ z oddílu Rozptyl.

## Výsledky

Pro cifry řetězového zlomku skoro každého reálného čísla, s $T_k=T(a_1,\ldots,a_k)$ a jmenovatelem $q_k$ sblíženého zlomku:

$$
\sigma_V^2=\lim_{k\to\infty}\frac{\operatorname{Var}(T_k)}{k}=0{,}7595\pm0{,}0002
$$

$$
\lim_{k\to\infty}\frac{\operatorname{Var}(2T_k-\pi\ln q_k)}{k\cdot\pi^2/(12\ln 2)}=2{,}7549\pm0{,}0004
$$

Druhá hodnota je na cifru $3{,}2689\pm0{,}0004$. Protože reziduum $2T_k-\pi\ln q_k$ má nulovou střední hodnotu a $\mathrm{vol}-2T$ je omezené, měla by stejná konstanta popisovat i rozptyl objemu dvoumůstkového článku při pevném $q$, tedy $\operatorname{Var}(\mathrm{vol})/\ln q\to2{,}7549$. Tento přechod stojí na větě o obnově a zde ověřen nebyl.

Uzavřený tvar neznáme. Čtyři až pět cifer na jeho hledání nestačí. Stejného typu je Hensleyho konstanta pro Eukleidův algoritmus.

## Metoda

Objem bloku $f_i$ rozložíme na tabulkovou funkci sedmice cifer $g(a_{i-3},\ldots,a_{i+3})$ a zbytek $r_i=f_i-g$. Tabulka jsou průměry tříd z běhů `gauss_volume.c`. Rozptyl je součet autokovariancí:

$$
\sigma^2=\sum_n\gamma_{gg}(n)+2\sum_n\gamma_{gr}(n)+\sum_n\gamma_{rr}(n).
$$

- $\gamma_{gg}$ z čistě ciferné simulace, 1,8e10 cifer ve dvou bězích.
- $\gamma_{gr}$ a $\gamma_{rr}$ z 2,4e7 řešených bloků ve dvou bězích.
- Pro reziduum se místo $g$ bere $h=2g-\pi(\ell-\bar\ell)$ a místo $r$ dvojnásobek, kde $\ell_i=\ln q_i-\ln q_{i-1}$.

| Složka | $\operatorname{Var}(T_k)/k$ | reziduum na cifru |
|:--|--:|--:|
| tabulková část | 0,76207 a 0,76231 | 3,24892 a 3,24944 |
| křížové členy | −0,00272 a −0,00273 | 0,01904 a 0,01911 |
| zbytek | 0,00011 | 0,00045 |
| **celkem** (ořez 12 kroků) | **0,75958** | **3,26871** |

Součet se při ořezu mezi 8 a 20 kroky mění o méně než 3e-4. Chyba je z rozdílu dvou nezávislých běhů.

Autokovariance rezidua: 4,1654, −0,7537, 0,3887, −0,1259, 0,0433, −0,0136, 0,0041, −0,0012. Poměr sousedních členů se blíží −0,31, což odpovídá druhému vlastnímu číslu Gaussova–Kuzminova operátoru (Wirsingova konstanta 0,3037).

Přímý odhad jen z řešených bloků dává 3,278 a 3,264 na cifru, tedy shodu s větším šumem.

## Reprodukce

Dvě jádra, asi 25 minut. Předpokládá soubory `w31_*.bin` a `w32_*.bin` z README.

```
gcc -O3 -march=native -o gvar gauss_variance.c -lm
python3 gauss_variance.py table
./gvar rcov 12000000 1000 61 g7.bin > rc61.txt &  ./gvar rcov 12000000 1000 62 g7.bin > rc62.txt & wait
./gvar gcov 9e9 71 g7.bin > gc71.txt &  ./gvar gcov 9e9 72 g7.bin > gc72.txt & wait
python3 gauss_variance.py sum gc71.txt gc72.txt -- rc61.txt rc62.txt
./gvar scov 12000000 1000 81 g7.bin > sc81.txt &  ./gvar scov 12000000 1000 82 g7.bin > sc82.txt & wait
./gvar hcov 9e9 91 g7.bin > hc91.txt &  ./gvar hcov 9e9 92 g7.bin > hc92.txt & wait
python3 gauss_variance.py sum hc91.txt hc92.txt -- sc81.txt sc82.txt
```

## Otevřené

1. Deterministický výpočet přes přenosový operátor na 10 a více cifer.
2. Ověřit přechod k pevnému $q$ přímo na dvoumůstkových článcích ve SnapPy.
3. Najít v literatuře centrální limitní větu pro objem; jedno hledání našlo jen výsledky pro signaturu a rod.
