# Hyperbolický objem na cifru řetězového zlomku

[English](README.md) · **Česky** · [Rozptylové konstanty](VARIANCE.cs.md) · [Přehled projektu](../../../README.cs.md)

[Poznámka 27](../../../research/27-block-order.md) · [Důkaz existence limity](gauss-limit.cs.md) · [Třetí pracovní verze (PDF)](../../../research/gauss-volume-review.pdf) · [Výsledky výpočtu](sensitivity.txt)

Pro typické reálné číslo se hyperbolický objem svazku na jednu cifru řetězového zlomku blíží společné limitě $V_G$. Původní odhad $1{,}86385838$ je blízko $\pi^3/(24\ln 2)$. Při změně tříd a vah se poslední číslice mění i o více než jednu odhadnutou výběrovou chybu. **Přesná rovnost je otevřená.** Existence limity ani její normalizace na této hypotéze nezávisejí.

| Veličina | Zdroj | Normalizace | Výsledek |
|:--|:--|:--|:--|
| $D_\ast(1/2)$ | Nezávislé bloky délky 1 nebo 2 se stejnou pravděpodobností | $2T/\sum_i a_i$ | [Intervalová kontrola](../density/README.cs.md) určuje po zaokrouhlení $1{,}85778317567$. |
| $V_G$ | Závislé cifry s Gaussovou mírou, bez horní meze | $T/k$ | Numericky přibližně $1{,}86386$. |

## Od cifer k délce geodetiky

Zvolme $x=[0;a_1,a_2,\ldots]$ s Gaussovou hustotou $1/((1+x)\ln 2)$ na $(0,1)$. Pro sudé $k$ označuje $T$ objem svazku s vláknem jednou propíchnutého toru a monodromií $L^{a_1}R^{a_2}\cdots L^{a_{k-1}}R^{a_k}$ při křivosti $-1$. Větší vlastní číslo této matice je dilatace $\lambda$. Příslušná délka na modulární ploše je $\ell=2\log\lambda$. Podle [Lévyho věty](https://webspace.science.uu.nl/~kraai101/LectureNotesMM-2.pdf#page=70) a [porovnání s konvergenty](gauss-limit.cs.md) pro skoro každé $x$ platí

$$
\frac{\log\lambda}{k}\to\frac{\pi^2}{12\ln 2},
\qquad \frac{\ell}{k}\to\frac{\pi^2}{6\ln 2}.
$$

Předpokládáme $V_G=\pi^3/(24\ln 2)$. Z uvedené limity pro délku by pak plynulo $T/\ell\to\pi/4$. Pro dvoumůstkový článek $K$ zvýšíme první a poslední cifru každou o jednu. Jmenovatel upraveného zlomku s úvodní nulou označme $q'_k$. Z [odhadu při řezu a porovnání jmenovatelů](gauss-limit.cs.md) plyne

$$
\mathrm{vol}(S^3\setminus K)=2T+O(1),
\qquad
\frac{\log q'_k}{k}\to\frac{\pi^2}{12\ln 2}.
$$

Tatáž hypotéza tedy pro typické prefixy sudé délky předpovídá $\mathrm{vol}(S^3\setminus K)\sim\pi\log q'_k$. Rovnoměrná volba nesoudělného čitatele při pevném jmenovateli vyžaduje samostatný argument.

V označení §7 poznámky 27 odpovídá vztah $T=6\pi\log\det_\Gamma M$ podmíněnému odhadu $\log\det_\Gamma M\sim(\log\lambda)/12=\ell/24$. První popis zaměnil $\ell$ a $\log\lambda$. Oprava faktoru dvě ponechává výpočet objemu beze změny.

## Co měří experiment

[Řešič](gauss_volume.c) používá pro blok délky $a$ jednu pantovou a $a-1$ nepantových vrstev. U dlouhých bloků se místo parametru $v$ pracuje s $t=\pi/2-v$. Newtonův krok řeší pětidiagonální soustavu. Z každého řetězce se ponechá vnitřních 20 000 bloků, na každém kraji je dalších 80. V režimu `word` se vyhodnotí prostřední perioda mezi 200 kopiemi slova.

Pro generování cifer se použije $\Pr(a\ge j\mid y)=(1+y)/(j+y)$ a aktualizace $y'=1/(a+y)$. Počáteční stav má Gaussovo rozdělení. Program pracuje v dvojité přesnosti a omezuje cifru při aktualizaci na $10^9$. Samotný výpočet objemu zkracuje bloky na 1 000 vrstev.

[Váhy trojic](gauss_weights.py) vycházejí z Gaussovy míry intervalů pro řetězové zlomky. Nekonečný součet se vyhodnocuje numericky. Třídy rozlišují cifry do mezí 8, 24 a 8 včetně koncových tříd, které sdružují všechny vyšší hodnoty. U pětic a sedmic doplňují váhy vnějších cifer podmíněné četnosti ze zvláštní simulace. Když v jemnější třídě schází vzorek objemu, [výpočet](gauss_estimate.py) použije průměr příslušné trojice a vypíše součet vah takto nahrazených tříd.

| Počet cifer v okně | Původní odhad | Jackknife, 8 dávek | Kontrolní odhad s hrubšími třídami | Jackknife, 6 dávek |
|--:|--:|--:|--:|--:|
| 3 | 1,86386301 | 1,2 × 10⁻⁵ | 1,86372188 | 4,78 × 10⁻⁵ |
| 5 | 1,86385788 | 3,3 × 10⁻⁶ | 1,86384055 | 1,94 × 10⁻⁵ |
| 7 | 1,86385838 | 6,5 × 10⁻⁷ | 1,86386380 | 1,21 × 10⁻⁵ |

Původní běh používá 56 milionů bloků a 12 miliard oken pro odhad podmíněných četností. Kontrolní běh se stejným řešičem, jinými semeny a mezemi 4, 12 a 4 používá 1,8 milionu bloků a 300 milionů oken. V kontrole sedmic dostalo průměr trojice přibližně 0,094 % celkové váhy. Všechny tři řádky v jednom běhu sdílejí data.

Odhad pro trojice v menším běhu je přibližně o 2,86 své směrodatné chyby pod navrženou hodnotou. Současně se změnila semena, velikost vzorku i meze tříd. Při sloučení tříd původních 56 milionů bloků podle mezí 4, 12 a 4 vychází pro trojice 1,86385708. Z těchto běhů nelze určit, jak velkou část rozdílu způsobily samotné meze.

Jackknife postupně vynechává jednu dávku objemů. Ponechává stejné odhady podmíněných četností. Nezahrnuje jejich nejistotu, vliv chybějících tříd, ořezu bloků, konečných okrajů ani numerického řešení. Při původním srovnání na společných cifrách byl výsledek pro ořez 64 nižší o $6{,}1\cdot10^{-5}$ a pro ořez 250 o $1{,}1\cdot10^{-6}$ oproti ořezu 1 000. To samo neurčuje chybu vůči neoříznuté limitě.

## Nezávislá kontrola vah

[Deterministický výpočet](gauss_measure.py) umožňuje nahradit simulaci vnějších cifer. Při zadané cifře $a$ přejde hustota $f$ před krokem Gaussova zobrazení na nenormalizovanou hustotu

$$
(\mathcal L_a f)(y)=\frac{f(1/(a+y))}{(a+y)^2}.
$$

Vzorec plyne ze substituce $x=1/(a+y)$. V koncové třídě se sečtou všechny větve od příslušné meze $A$ včetně. Začneme s Gaussovou hustotou, aplikujeme sedm takových operátorů a výslednou hustotu integrujeme na $[0,1]$. Tím získáme váhu každé ze 221 184 tříd.

Program v každém kroku interpoluje hustotu v Čebyševových uzlech. Pro monom $x^j$ se součet přes koncovou třídu rovná Hurwitzově zeta funkci $\zeta(j+2,A+y)$. Mezi výpočty s 18 a 24 uzly byl součet absolutních rozdílů vah $6{,}6\cdot10^{-14}$. U všech sedmic bez koncových tříd se navíc přímo vyhodnotila Gaussova míra intervalu daného konvergenty. Největší absolutní rozdíl byl menší než $10^{-16}$. Jde o kontrolu numerické stability.

Na menším vzorku lze oddělit vliv odhadu vah od způsobu doplnění chybějících tříd. Řádek „5, potom 3“ nejprve použije průměr příslušné pětice a jen při její absenci přejde k trojici.

| Náhrada chybějící sedmice | Váhy ze simulace | Deterministické váhy |
|:--|--:|--:|
| 3 | 1,86386380 | 1,86385982 |
| 5, potom 3 | 1,86385551 | 1,86385160 |

Tyto čtyři odhady používají stejných 1,8 milionu bloků. Deterministické váhy odstraňují výběrovou chybu vnějších četností. Nejistota podmíněných objemů v jednotlivých třídách zůstává.

## Citlivost na všech 56 milionech bloků

Dne 20. prosince jsme zopakovali všech osm dávek původního řešiče a samostatnou simulaci 12 miliard oken. Všechny tři původní odhady vyšly stejně na osm zobrazovaných míst. Pak jsme na stejných objemech změnili způsob výpočtu vah a doplnění nepozorovaných sedmic.

| Třídy středních tří cifer | Náhrada | Váhy ze simulace | Deterministické váhy | Podmíněná chyba odhadu s deterministickými vahami |
|:--|:--|--:|--:|--:|
| 8, 24, 8 | 3 | 1,86385838 | 1,86385947 | 0,00000065 |
| 8, 24, 8 | 5, potom 3 | 1,86385737 | 1,86385846 | 0,00000065 |
| 4, 12, 4 | obě volby | 1,86385127 | 1,86385239 | 0,00000211 |

V původním členění připadá na chybějící sedmice 0,02846 % deterministické váhy. Změna náhrady posune výsledek přibližně o $1{,}01\cdot10^{-6}$. Samotná změna vah posune první dva odhady opačným směrem přibližně o $1{,}09\cdot10^{-6}$.

Osm řádků pro sedmice v [úplném výstupu](sensitivity.txt) dává po zaokrouhlení šest různých odhadů. Rozpětí $1{,}86385947-1{,}86385127=8{,}20\cdot10^{-6}$ odpovídá přibližně **12,6násobku** podmíněné směrodatné chyby původního odhadu $6{,}53\cdot10^{-7}$ podle metody jackknife. Vliv volby metody převažuje nad touto chybou. Řádky sdílejí data, takže poměr slouží jen k porovnání velikostí. S hypotézou se odhady shodují zhruba na šest platných číslic. Sedmička udává délku vstupního okna.

[Úplný výstup](sensitivity.txt) uvádí také pětice a trojice. Volba `--coarse` pro tento test slučuje třídy ve velkém běhu, který používá jiná semena než samostatná menší kontrola.

## Reprodukce

Spouštějte v tomto adresáři s GCC, Pythonem, NumPy a mpmath. Pro každý vzorek používejte čistý adresář s vlastními výstupy. Výpočet načte všechny soubory odpovídající `w*_*.bin` a `d*.big`. Parametr počtu bloků se zaokrouhluje nahoru na násobek 20 000.

```sh
gcc -O3 -march=native -o gv gauss_volume.c -lm
./gv word 3 1
./gv word 3 1 1 1 4 1 14 3 30 3 2 5 19 2
python3 gauss_weights.py
```

Očekávané objemy jsou 2,989120282929 a 29,741450941259. Pro menší kontrolu použijte následující příkazy.

```sh
./gv digits 3e8 231 d231.big
./gv 300000 1000 232 w232 6
python3 gauss_estimate.py --coarse
python3 gauss_estimate.py --coarse --quadrature
```

Pro původní běh začněte znovu s čistou kopií a zopakujte sestavení a výpočet vah. Dvojice běhů lze spustit souběžně.

```sh
./gv 7000000 1000 31 w31 4
./gv 7000000 1000 32 w32 4
./gv digits 6e9 41 d41.big
./gv digits 6e9 42 d42.big
python3 gauss_estimate.py
python3 gauss_estimate.py --quadrature
python3 gauss_estimate.py --coarse
python3 gauss_estimate.py --coarse --quadrature
```

Při použití samotné volby `--quadrature` lze vynechat běhy `./gv digits`. Výpočet objemů i základních vah trojic je nadále nutný.

## Doplňkové kontroly

[Porovnání se SnapPy](snappy_check.py) vyžaduje topologické balíčky SnapPy a spherogram. U původních vzorků slov délky 4 až 16 s ciframi omezenými na 30 byly odchylky řádu $10^{-13}$ až $10^{-12}$. Pro články se použil ořez 60. Řešení se záporně orientovanými čtyřstěny zůstala v souhrnu. Jde o numerickou kontrolu, která nemá přesnost intervalového certifikátu.

```sh
python3 snappy_check.py bundle 1 3
python3 snappy_check.py link 3 20 150
python3 snappy_check.py link 3 40 80
./gv var 12000000 1000 51
```

Po opravě uzávěru racionálního spletu z 21. prosince 2026 vycházejí průměry rozdílu $\mathrm{vol}-2T$ −3,893 při $k=20$ a −4,038 při $k=40$. Dřívější hodnoty −9,060 a −9,050 pocházely z čitatelového uzávěru spletu $p/q'$, který má determinant $p$ a vynechává první cifru. Viz [ověřovací poznámku](../../../verification/issue-1/README.cs.md). [Matematický odhad](gauss-limit.cs.md) omezuje absolutní hodnotu tohoto rozdílu nezávisle na délce. Netvrdí, že rozdělení rozdílu je stejné při libovolném $k$.

Režim `var` vypisuje délku okna, počet oken, dva průměry, dva rozptyly a kovarianci. Součty se dělí délkou okna. První veličinou je objem při daném ořezu, druhou $\sum_i -2\log y_i$, která se od délky $\ell$ pro generované cifry liší o omezený okrajový člen. Původní dva běhy na 24 milionech bloků naznačily rozptyl objemu na cifru kolem 0,775. Pro tvrzení o přesné asymptotické hodnotě tento vzorek nestačí.

Další otázkou je odhadnout chybu ořezu vůči nekonečnému modelu a vyčíslit $V_G$ nezávislou metodou. Shoda s navrženým výrazem sama o sobě neurčuje důvod ani přesnost shody.
