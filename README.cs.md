# Hyperbolický objem na cifru řetězového zlomku

[English](README.md) · **Česky**

## Hlavní výsledky

Pro typické reálné číslo se hyperbolický objem svazku na jednu cifru řetězového zlomku blíží společné limitě $V_G$. Původní odhad $1{,}86385838$ je blízko $\pi^3/(24\ln 2)$. Při změně tříd a vah se poslední číslice mění i o více než jednu odhadnutou výběrovou chybu. **Přesná rovnost je otevřená.** Existence limity ani její normalizace na této hypotéze nezávisejí.

- [Gaussovy cifry, objem na cifru a délka geodetiky](experiments/issue-17-entropy-volume/gauss/gauss-limit.cs.md)
- [Výpočet, výsledky a reprodukce](experiments/issue-17-entropy-volume/gauss/README.cs.md) · [Citlivost odhadu](experiments/issue-17-entropy-volume/gauss/sensitivity.txt) · [SnapPy](experiments/issue-17-entropy-volume/gauss/snappy_check.py)
- [Rozptylové konstanty objemu pro Gaussovy cifry](experiments/issue-17-entropy-volume/gauss/VARIANCE.cs.md) · [C](experiments/issue-17-entropy-volume/gauss/gauss_variance.c) · [Python](experiments/issue-17-entropy-volume/gauss/gauss_variance.py)

## Pořadí bloků a hyperbolický objem

[Research Note 27](research/27-block-order.md) · [English PDF](research/block-order-en.pdf) · [České PDF](research/block-order-cs.pdf) · [Český text](experiments/issue-17-entropy-volume/density/studie.md)

- [Reproduction guide](experiments/issue-17-entropy-volume/density/) · [Přepočet](experiments/issue-17-entropy-volume/density/README.cs.md)
- [Nezávislé ověření](verification/issue-17/README.cs.md) · [Rychlá kontrola výpočtů](verification/issue-17/USAGE.cs.md)
- [Entropie, korelace a hyperbolický objem](experiments/issue-17-entropy-volume/README.cs.md)

## Hypotéza o přesné hodnotě

Pro sudé $k$ vezmeme prvních $k$ cifer řetězového zlomku a krajní dvě cifry zvýšíme každou o jednu. Označme $K_k$ příslušný dvoumůstkový článek a $q'_k$ jmenovatel upraveného zlomku s úvodní nulou. Pro skoro každé výchozí číslo jsou podle [odvození](experiments/issue-17-entropy-volume/gauss/gauss-limit.cs.md) následující dvě hypotézy ekvivalentní.

$$
V_G=\frac{\pi^3}{24\ln 2}
\quad\Longleftrightarrow\quad
\operatorname{vol}(S^3\setminus K_k)\sim\pi\ln q'_k.
$$

Obě tvrzení zůstávají otevřená. Rovnoměrná volba čitatele při pevném jmenovateli dává jiné rozdělení.

## Numerické výsledky

[Studie rozptylu](experiments/issue-17-entropy-volume/gauss/VARIANCE.cs.md) odhaduje pro velký pevný počet cifer $k$ hodnotu $\operatorname{Var}(T_k)/k$ na $0{,}7595\pm0{,}0002$. Nejistota vychází z porovnání běhů. Přenos na pevné $q$ zůstává otevřený.

Pro nezávislé stejně pravděpodobné bloky délky 1 nebo 2 je veličinou zájmu objem na křížení $2T_k/\sum_i a_i$. [Celočíselný certifikát](experiments/issue-17-entropy-volume/density/README.cs.md) určuje limitu po zaokrouhlení na $D_\ast(1/2)=1{,}85778317567$.

## Rychlá kontrola

Z kořene repozitáře lze na 64bitovém Linuxu s Pythonem 3.12, GNU Make a GCC ověřit uložené meze a spustit nezávislý výpočet na krátkých slovech.

```sh
make -C experiments/issue-17-entropy-volume/density quick
python3 verification/issue-17/quick_check.py
```

## Zdroje a citace

Geometrickou konstrukci popisuje [Guéritaud s dodatkem Futera](https://msp.org/gt/2006/10-3/gt-v10-n3-p01-s.pdf). U kódu a dat uveďte *The Universe Knowing Itself contributors, Hyperbolic Volume, Continued Fractions and the Gauss Measure* (2026), cestu k souboru a [použitou revizi](https://github.com/Softici-cz/hyperbolic-volume/commits/main/). Jde o pracovní výzkumné materiály vytvořené s pomocí AI.

[Citační údaje](CITATION.cff) · [Poznámka 27](experiments/issue-17-entropy-volume/density/studie.md) · [Nezávislé ověření](verification/issue-17/README.cs.md) · [Data a kontrolní součty](experiments/issue-17-entropy-volume/README.cs.md) · [CC BY-SA 4.0](LICENSE)
