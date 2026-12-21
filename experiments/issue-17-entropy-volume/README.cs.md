# Entropie, korelace a hyperbolický objem

[English](README.md) · **Česky** · [Přehled projektu](../../README.cs.md)

Pracovní podklady ke studiím o entropii a objemu z 18. prosince 2026.

## Co je prokázáno

[Poznámka 27](../../research/27-block-order.md) · [Český text](density/studie.md) · [Přepočet](density/README.cs.md) · [Nezávislá implementace](../../verification/issue-17/README.cs.md)

Pro nezávislé stejně pravděpodobné bloky délky 1 a 2 dává celočíselný certifikát po zaokrouhlení $D_\ast(1/2)=1{,}85778317567$ na jedno křížení. Jemnější číslice v tabulkách extrapolací nejsou certifikované. Lokální pořadí bloků mění hustotu i při stejném složení a počtu přechodů.

[Experiment s Gaussovými ciframi](gauss/README.cs.md) studuje jiný zdroj a objem na jednu cifru. [Odvození](gauss/gauss-limit.cs.md) dává existenci limity $V_G$. Rovnost s $\pi^3/(24\ln 2)$ zůstává hypotézou. Pro $D_\ast(1/2)$ ji interval rovnou vylučuje.

## Jak číst starší podklady

Následující archivy uchovávají výsledky z 18. prosince. Kontrola zopakovala souhrnné výpočty a porovnala meze s tabulkami. Neopakovala všechny výpočty triangulací a intervalů z výchozích slov. Oba archivy obsahují anglickou i českou verzi studie a návodu. Odkazy a kontrolní součty jsme aktualizovali. Naměřená data a výpočetní postupy zůstaly stejné.

## Minimální detekovatelný řád korelace

- [Minimalni-rad-korelace.md](Minimalni-rad-korelace.md) popisuje definici citlivosti, výsledky pro šest rodin a pracovní odvození limitních mezí pro dvoumůstkové články a třípramenné copy. [Anglický překlad](minimum-correlation-order.md)
- [Minimalni-rad-korelace-data.zip](Minimalni-rad-korelace-data.zip) obsahuje zdrojové kódy, výsledky, vstupní tabulky a obě verze poznámky. Návod k přepočtu najdete po rozbalení v souboru `Minimalni-rad-korelace/README.cs.md`.

## Původní experiment s entropií a objemem

- [Entropie-a-objem.pdf](Entropie-a-objem.pdf) obsahuje výsledky, graf, odvození pracovních mezí a literaturu. [Anglické PDF](entropy-and-volume.pdf)
- [Entropie-a-objem-data.zip](Entropie-a-objem-data.zip) obsahuje kód, data, náhodná semena, úhlové tabulky, čtyři triangulace a obě verze zprávy.

Po rozbalení otevřete `Entropie-a-objem/README.cs.md`. Soubor `SHA256SUMS` v témže adresáři umožňuje ověřit jednotlivé soubory před přepočtem.

## Kontrolní součty SHA-256

```text
e182a8c02317d57016d39aab99198c484247415fbee7231f1b57736869d36253  minimum-correlation-order.md
9ff3c489180ce96dad575273c1dc6e8a2a4a57e45827881899391c00da8478c3  entropy-and-volume.pdf
505e799d0e4ff410d084a4a4a5e2f5377d8d6cd353a5845c21d16ebee5d35e5c  Minimalni-rad-korelace.md
d2475b4885daf359766a5eb05bcf09cc177945ae509b7a7953248729b09f6247  Entropie-a-objem.pdf
0663f05e05205ce766ab72fdff36b7a00f9c47f36a676fb0404619c61da13148  Minimalni-rad-korelace-data.zip
8ea1dbf87b53f4078c2f57910a83203ddd6961f62902100c365fe08cff594520  Entropie-a-objem-data.zip
```
