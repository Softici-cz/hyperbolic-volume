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
247ca78bc1e68430ff11eb552dbc8a2a007a797b0b0ab1d6b61f17de1261dfd2  minimum-correlation-order.md
9ff3c489180ce96dad575273c1dc6e8a2a4a57e45827881899391c00da8478c3  entropy-and-volume.pdf
9f683ecfed26449050c64e73e6e92c6dadda37051560ca3d17e77e20a8ca25c4  Minimalni-rad-korelace.md
d2475b4885daf359766a5eb05bcf09cc177945ae509b7a7953248729b09f6247  Entropie-a-objem.pdf
dc62bed074eb4bc29bd00a1768b333fcae39b33cd31a5a36c9c8708a17b58cae  Minimalni-rad-korelace-data.zip
4909f540f0f736c3e6d6d967e19fde75dd54588531f02e7164bf2790f70dd056  Entropie-a-objem-data.zip
```
