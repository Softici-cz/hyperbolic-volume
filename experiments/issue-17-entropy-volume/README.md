# Entropie, korelace a hyperbolický objem

Pracovní podklady k [issue #17](https://github.com/Softici-cz/the-universe-knowing-itself/issues/17) z 18. prosince 2026.

## Co je prokázáno

[Poznámka 27](../../research/27-block-order.md) · [Český text](density/studie.md) · [Přepočet](density/README.cs.md) · [Nezávislá implementace](../../verification/issue-17/)

Pro nezávislé stejně pravděpodobné bloky délky 1 a 2 dává celočíselný certifikát po zaokrouhlení $D_\ast(1/2)=1{,}85778317567$ na jedno křížení. Jemnější číslice v tabulkách extrapolací nejsou certifikované. Lokální pořadí bloků mění hustotu i při stejném složení a počtu přechodů.

[Experiment s Gaussovými ciframi](gauss/README.cs.md) studuje jiný zdroj a objem na jednu cifru. [Odvození](gauss/gauss-limit.md) dává existenci limity $V_G$. Rovnost s $\pi^3/(24\ln 2)$ zůstává hypotézou. Pro $D_\ast(1/2)$ ji interval rovnou vylučuje.

## Jak číst starší podklady

Následující archivy uchovávají výsledky z 18. prosince. Kontrola zopakovala souhrnné výpočty a porovnala meze s tabulkami. Neopakovala všechny výpočty triangulací a intervalů z výchozích slov. V samostatném textu jsme upravili odkaz a matematickou sazbu. [Původní verze](https://github.com/Softici-cz/the-universe-knowing-itself/blob/0041dd1b4d86836cedb1ff34f59a032987deb390/experiments/issue-17-entropy-volume/Minimalni-rad-korelace.md) je též součástí archivu.

## Minimální detekovatelný řád korelace

- [Minimalni-rad-korelace.md](Minimalni-rad-korelace.md) popisuje definici citlivosti, výsledky pro šest rodin a pracovní odvození limitních mezí pro dvoumůstkové články a třípramenné copy.
- [Minimalni-rad-korelace-data.zip](Minimalni-rad-korelace-data.zip) obsahuje zdrojové kódy, výsledky, vstupní tabulky a kopii poznámky. Návod k přepočtu najdete po rozbalení v souboru `Minimalni-rad-korelace/README.md`.

## Původní experiment s entropií a objemem

- [Entropie-a-objem.pdf](Entropie-a-objem.pdf) obsahuje výsledky, graf, odvození pracovních mezí a literaturu.
- [Entropie-a-objem-data.zip](Entropie-a-objem-data.zip) obsahuje kód, data, náhodná semena, úhlové tabulky, čtyři triangulace a kopii zprávy.

Po rozbalení otevřete `Entropie-a-objem/README.md`. Soubor `SHA256SUMS` v témže adresáři umožňuje ověřit jednotlivé soubory před přepočtem.

## Kontrolní součty SHA-256

```text
bfafdbef13f545eb88fccfbefc4c4761e875434737da8ce3377b079bb2f9a81d  Minimalni-rad-korelace.md
de7de6c051652fd8c423a17f497506db02781257ae42e97444727eff817e1a0d  Minimalni-rad-korelace-data.zip
c1a0005cf236580ec8b9bff19eb05e8eb777f4525af48abb603f3ae7c9971acb  Entropie-a-objem.pdf
f5dd0c7ee5e76c356f0ce696654f2268949da118c582b80caf70c701c4fec835  Entropie-a-objem-data.zip
```
