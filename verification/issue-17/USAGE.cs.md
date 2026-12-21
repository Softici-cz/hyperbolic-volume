# Rychlá kontrola nezávislých výpočtů objemu

[English](USAGE.md) · **Česky** · [Nezávislé ověření](README.cs.md) · [Přehled projektu](../../README.cs.md)

Z kořene repozitáře spusťte v Pythonu 3.10 nebo novějším s GCC na 64bitovém Linuxu

```sh
python3 verification/issue-17/quick_check.py
```

Skript sestaví oba programy v dočasné složce. Zkontroluje objem tří slov, krajní hodnoty ztráty na přechod a násobnosti všech 256 slov délky osm, otevřený řetězec, oba paritní zdroje, lokální meze při poloměru tři a chování při neplatných vstupech. Nepoužívá síť, externí balíčky Pythonu ani předpočtené výstupní soubory. Úplný celočíselný certifikát zajišťuje samostatný [výpočet k poznámce 27](../../experiments/issue-17-entropy-volume/density/README.cs.md).

## Ruční spuštění

Následující příkazy se spouštějí v tomto adresáři.

```sh
gcc -O3 -std=c11 gf.c -o gf -lm
gcc -O3 -std=c11 localbound.c -o localbound -lm
printf '11\n22\n1122\n' | ./gf words
./gf cyc 8
./gf open 6
./gf parity 6 -1
./localbound 3
```

Příkazy z původního `run.sh` zůstávají platné. Neplatný argument nebo slovo vrátí kód 2. Při chybě řešiče se výpočet zastaví. Skripty načítající výstup mají vždy kontrolovat návratový kód. Úplný běh `run.sh` přepisuje výsledkové soubory. Pro srovnání s archivem jej spouštějte v pracovní kopii.

| Příkaz | Přijímaný vstup |
|:--|:--|
| `gf words`, `gf wdump` | Slova oddělená bílými znaky. Každé má sudý počet cifer z množiny 1 až 9 a součet cifer nejvýše 128. U `words` je $P=-1$ zástupná hodnota, pokud slovo obsahuje cifru větší než 2. |
| `gf cyc k`, `gf open k` | Sudé $k$ od 2 do 30. Výčet má $2^k$ slov. |
| `gf parity k eta` | $k$ od 6 do 42 dělitelné šesti, znaménko `1`, `+1` nebo `-1`. |
| `localbound h` | Na 64bitovém Linuxu celé $h$ od 1 do 15. Počet oken je $2^{2h+5}$. |

Horní hranice vstupů vycházejí z velikosti polí a celočíselných typů. Výpočet poblíž těchto mezí může vyžadovat desítky gigabajtů paměti nebo velmi dlouhý běh. Původní reprodukční sada používá $k\le20$ a $h\le8$.
