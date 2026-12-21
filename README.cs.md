# Hyperbolický objem na cifru řetězového zlomku

[English](README.md) · **Česky**

**Miroslav Koci** · Softici s.r.o. · [Původní kód a data na Zenodu](https://doi.org/10.5281/zenodo.25468225)

Pro typické reálné číslo se hyperbolický objem svazku na jednu cifru řetězového zlomku blíží společné limitě $V_G$. Původní odhad $1{,}86385838$ je blízko $\pi^3/(24\ln 2)$. Při změně tříd a vah se poslední číslice mění i o více než jednu odhadnutou výběrovou chybu. **Přesná rovnost je otevřená.** Existence limity ani její normalizace na této hypotéze nezávisejí.

## Hyperbolický objem typických řetězových zlomků

[Třetí pracovní verze v angličtině (PDF)](research/gauss-volume-review.pdf) · [LaTeX](research/gauss-volume-review.tex) · [Numerické kontroly](verification/issue-1/README.cs.md) · [Diskuse v issue #1](https://github.com/Softici-cz/hyperbolic-volume/issues/1)

Proč by na jednotku délky geodetiky měl připadat objem $\pi/4$? Návrh důkazu vychází z průměrování přes směry na modulární ploše. [Dvoustránkový výpočet (PDF)](research/hessian-normalization.pdf) porovnává tři konvence pro Hessian na Bersově řezu. Převody mezi nimi ještě vyžadují nezávislou kontrolu. Viz [zdrojový soubor](research/hessian-normalization.tex) a [issue #3](https://github.com/Softici-cz/hyperbolic-volume/issues/3).

## Gaussův model

- [Gaussovy cifry, objem na cifru a délka geodetiky](experiments/issue-17-entropy-volume/gauss/gauss-limit.cs.md)
- [Výpočet, výsledky a reprodukce](experiments/issue-17-entropy-volume/gauss/README.cs.md) · [Citlivost odhadu](experiments/issue-17-entropy-volume/gauss/sensitivity.txt) · [SnapPy](experiments/issue-17-entropy-volume/gauss/snappy_check.py)
- [Rozptylové konstanty objemu pro Gaussovy cifry](experiments/issue-17-entropy-volume/gauss/VARIANCE.cs.md) · [C](experiments/issue-17-entropy-volume/gauss/gauss_variance.c) · [Python](experiments/issue-17-entropy-volume/gauss/gauss_variance.py)

## Pořadí bloků a hyperbolický objem

[Research Note 27](research/27-block-order.md) · [English PDF](research/block-order-en.pdf) · [České PDF](research/block-order-cs.pdf) · [Český text](experiments/issue-17-entropy-volume/density/studie.md)

- [Reproduction guide](experiments/issue-17-entropy-volume/density/) · [Přepočet](experiments/issue-17-entropy-volume/density/README.cs.md)
- [Nezávislé ověření](verification/issue-17/README.cs.md) · [Rychlá kontrola výpočtů](verification/issue-17/USAGE.cs.md)
- [Entropie, korelace a hyperbolický objem](experiments/issue-17-entropy-volume/README.cs.md)

## Jedna hypotéza a její důsledky

Hypotéza se týká středního objemu svazku na cifru při Gaussově míře.

$$
V_G = \frac{\pi^3}{24\ln 2}.
$$

Uvažujme prvních $k$ cifer typického reálného čísla pro sudá $k$. Délku geodetiky označme $\ell_k$. První a poslední cifru zvýšíme každou o jednu. Tím získáme dvoumůstkový článek $K_k$. Jmenovatel upraveného řetězového zlomku s úvodní nulou označme $q'_k$.

Z Lévyho věty a [odhadů jmenovatelů](experiments/issue-17-entropy-volume/gauss/gauss-limit.cs.md) plyne pro skoro každé výchozí číslo $\ln q'_k/k\to L_0$ a $\ell_k/k\to 2L_0$, kde $L_0=\pi^2/(12\ln 2)$. Pro článek potřebujeme ještě geometrický odhad $\mathrm{vol}(S^3\setminus K_k)=2T_k+O(1)$. Z téže hypotézy by tedy plynuly obě limity

$$
\frac{T_k}{\ell_k}\to\frac{\pi}{4},
\qquad
\frac{\mathrm{vol}(S^3\setminus K_k)}{\ln q'_k}\to\pi.
$$

Pokud hypotéza platí, poměr objemu k [Burtonově horní mezi](https://arxiv.org/abs/1704.02344) $2\pi\ln\det K_k$ se blíží jedné polovině, protože $\det K_k=q'_k$. Rovnoměrnou volbu nesoudělného čitatele při pevném jmenovateli rozebíráme zvlášť v §7 návrhu.

## Numerické výsledky

V [analýze 56 milionů bloků](experiments/issue-17-entropy-volume/gauss/sensitivity.txt) vycházejí pro sedmiciferná okna při různém členění tříd, vážení a doplňování chybějících tříd odhady od 1,86385127 do 1,86385947. Rozpětí odpovídá **12,6násobku směrodatné chyby původního odhadu** podle metody jackknife při pevných vahách. Vliv volby metody tedy převažuje nad takto odhadnutou výběrovou chybou. Varianty sdílejí data a s hypotézou se shodují zhruba na šest platných číslic. Rozpětí nemá přiřazenou hladinu spolehlivosti.

[Studie rozptylu](experiments/issue-17-entropy-volume/gauss/VARIANCE.cs.md) sleduje objem svazku $T_k$ při pevném sudém počtu cifer $k$. Pro velká $k$ vychází odhad rozptylu na cifru

$$
\frac{\mathrm{Var}(T_k)}{k} \approx 0{,}7595 \pm 0{,}0002.
$$

Nejistota vychází z rozdílů mezi běhy. Otázka rozptylu při pevném jmenovateli $q$ zůstává otevřená.

Pro nezávislé stejně pravděpodobné bloky délky 1 nebo 2 je veličinou zájmu objem na křížení $2T_k/\sum_i a_i$. [Celočíselný certifikát](experiments/issue-17-entropy-volume/density/README.cs.md) určuje limitu po zaokrouhlení na $D_\ast(1/2)=1{,}85778317567$.

**Oprava výpočtu pro dvoumůstkové články.** Pro zlomek $p/q'$ je třeba použít čitatelový uzávěr racionálního spletu $q'/p$. V [opravených výpočtech ve SnapPy](verification/issue-1/README.cs.md#oprava-kontroly-článků-ve-snappy) vyšel průměr rozdílu $\mathrm{vol}-2T$ při 20 cifrách −3,893 a při 40 cifrách −4,038. Oprava se týká jen kontroly objemu článků. Odhady objemu svazku a jeho rozptylu pocházejí ze samostatného výpočtu.

## Rychlá kontrola

Z kořene repozitáře lze na 64bitovém Linuxu s Pythonem 3.12, GNU Make a GCC ověřit uložené meze a spustit nezávislý výpočet na krátkých slovech.

```sh
make -C experiments/issue-17-entropy-volume/density quick
python3 verification/issue-17/quick_check.py
```

## Zdroje a citace

Geometrickou konstrukci popisuje [Guéritaud s dodatkem Futera](https://msp.org/gt/2006/10-3/gt-v10-n3-p01-s.pdf).

Práci citujte jako Miroslav Koci, *Hyperbolic volume along typical continued fractions*, třetí pracovní verze (2026), s uvedením použité revize na GitHubu. Pro srovnání je k dispozici [druhá verze s opravou výpočtu ve SnapPy](https://github.com/Softici-cz/hyperbolic-volume/tree/24072d0022d057424e3725c50d77fec01c74e78b).

Při použití původního kódu nebo dat citujte Miroslav Koci (2026), *Hyperbolic Volume, Continued Fractions and the Gauss Measure*, Softici s.r.o., Zenodo, [doi:10.5281/zenodo.25468225](https://doi.org/10.5281/zenodo.25468225). Uveďte také použitou verzi a soubor. Jde o pracovní výzkumné materiály vytvořené s pomocí AI.

[Citační údaje](CITATION.cff) · [Poznámka 27](experiments/issue-17-entropy-volume/density/studie.md) · [Nezávislé ověření](verification/issue-17/README.cs.md) · [Data a kontrolní součty](experiments/issue-17-entropy-volume/README.cs.md)

## Licence

- Zdrojové kódy, skripty a sestavovací soubory mají [licenci MIT](LICENSE). Držitelem práv ke kódu je Softici s.r.o.
- Články, dokumentace, grafy a data této verze mají licenci [CC BY 4.0](docs/CC-BY-4.0.txt). Při dalším šíření uveďte původ, odkaz na [licenci](https://creativecommons.org/licenses/by/4.0/deed.cs) a případné změny.

Stejné rozdělení platí i uvnitř archivů ZIP. U převzatých materiálů platí jejich vlastní podmínky. [Předchozí verze](https://github.com/Softici-cz/hyperbolic-volume/tree/9c198ce60f2469304b187304dd57bcf759027b6a) zůstává dostupná za původních podmínek.
