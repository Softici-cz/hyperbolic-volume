# Nezávislé ověření · limitní objem na křížení $D_\ast$ pro náhodné bloky {1,2}

[English](README.md) · **Česky** · [Přehled projektu](../../README.cs.md)

[Poznámka 27](../../research/27-block-order.md) · [Rychlá kontrola](USAGE.cs.md) · [Experimenty](../../experiments/issue-17-entropy-volume/README.cs.md)

## Výsledek k 20. prosinci 2026

**Pro nezávislé bloky délky 1 a 2 se stejnou pravděpodobností je zaručeno 11 desetinných míst po zaokrouhlení.** Původní kontrola z 19. prosince ověřila konečné periody nezávislou implementací a racionální výpočty nad archivovanými součty. Při další kontrole jsme spustili i [úplný certifikát](../../experiments/issue-17-entropy-volume/density/README.cs.md) příkazem `make full`. Přes všech 268 435 456 oken vznikl soubor shodný s `bounds.txt` po jednotlivých bajtech. Příkaz `python3 check_curve.py 0.5` dává

$$
1{,}857783175667707 \le D_\ast(1/2) \le 1{,}857783175673383.
$$

Stejný výpočet omezuje pravděpodobnost dvojky v minimu na interval $[0{,}89016870497,0{,}89016870504]$ a hodnotu minima na $[1{,}8301357899118,1{,}8301357899121]$. Zopakovali jsme též test 4 096 krátkých slov. Číslice nad rámec těchto mezí v následujících extrapolacích slouží k porovnání metod.

[Gaussovy cifry](../../experiments/issue-17-entropy-volume/gauss/README.cs.md) mají neomezené délky a závislosti. Jejich limitní objem na cifru $V_G$ je jiná veličina. Výraz $\pi^3/(24\ln 2)$ se týká hypotézy o $V_G$ a leží o více než 0,00607522 nad horní mezí pro $D_\ast(1/2)$.

## Co je v adresáři

| Soubor | Účel |
|:--|:--|
| `gf.c` | Vlastní maximalizátor součtu Lobačevského funkcí (Guéritaud, Table 1; Futer, App. A) v parametrizaci $w_i\in(0,\pi)$; hustý Newton s Choleského rozkladem, `long double`. Cyklický řetěz (svazek) i otevřený řetěz (dvoumůstkový článek). Režimy `words`, `wdump`, `cyc k`, `open k`, `parity k eta`. |
| `snappy_check.py/.txt` | 35 slov (délky 2–30): T proti `b++L..R..` (max. odchylka 4e-14), 2T proti doplňku uzávěru 3-copu **s osou** (4-cop β·σ3σ2σ1σ1σ2σ3), V(uzávěr) proti 2T, 2P proti dvoumůstkovému článku. |
| `snappy_ratio.py/.txt` | Poměr součtů čistě ze SnapPy pro k = 8, 10, 12. |
| `cyc_k.txt` | Součty T přes všech $2^k$ slov podle počtu dvojek (k = 2..20) + extrémy Věty 1. |
| `open_k.txt` | Součty P (otevřený řetěz) přes všech $2^k$ slov (k = 2..18). |
| `extrap.py/.txt` | Poměry součtů, Wynnův ε-algoritmus, otevřené diference, $p_0$, $p_1$. |
| `localbound.c`, `lb_7.txt`, `lb_8.txt` | Vlastní a posteriori enkluze: lokální pravidlo = optimum cyklického řetězce na kontextu 2h+1 bloků, okna 2h+5 bloků, $F(w)\le T\le F(w)+3\lVert\nabla_w F\rVert^2$. |
| `structure_check.py/.txt` | Spektrum hessiánu, rychlost zapomínání, test a posteriori nerovnosti, T−P. |
| `parity.txt` | Paritní zdroje (U,V,ηUV), k = 6, 12, 18. |
| `defect.py/.txt` | Rozvinutí: poruchový výpočet $D_\ast'(1)$, $D_\ast'(0)$ z ceny osamocené poruchy; numerická konvexita. |
| `det_density.py/.txt` | Rozvinutí: determinantová hustota téhož zdroje (Ljapunovův exponent). |
| `run.sh` | Reprodukce všeho (jedno jádro, řádově 10 min CPU). |

## Výsledky

### 1. Konečné periody (nezávisle implementováno + SnapPy)

| k | Dřívější odhad | `gf.c` (vlastní) | SnapPy |
|--:|:--|:--|:--|
| 8 | 1,857753851734 | 1,857753851734130 | 1,857753851734 |
| 10 | – | 1,857779710465763 | 1,857779710466 |
| 12 | 1,857782766123 | 1,857782766122548 | 1,857782766123 |
| 16 | 1,857783169948 | 1,857783169948043 | – |
| 20 | 1,857783175589 | 1,857783175589032 | – |

Známé hodnoty: T(11) = 2v₃ = 2,029883212819 (osmička), T(22) = 4G, T(1122)/3 = 1,875126083189,
vše shodně se SnapPy i s autorovým `small.txt`.

### 2. Normalizace (SnapPy, 35 slov)

- `vol(S³ ∖ (uzávěr copu ∪ osa)) = 2T` na 1e-13 ve všech případech. Zdůvodnění: jednou propíchnutý torus i
  čtyřikrát propíchnutá sféra nakrývají orbifold S²(2,2,2,∞) (2× resp. 4×), monodromie σ₁→L, σ₂⁻¹→R.
- `2T − vol(uzávěr copu)`: k·(2T−V) ∈ [18; 29] pro k = 4..30, tj. ztráta ≈ 25/k → 0 (shoda s O(1/k) z FKP).
- `vol(dvoumůstkový [a₁+1,…,a_k+1]) = 2P` na 1e-13; diagram má s+2 křížení a je alternující.
  T−P ∈ [1,16; 1,98] na 244 slovech (autorská mez 13v₃ = 13,19 je velmi volná).
- Diagramy uzávěrů copů jsou alternující (spherogram); c = s plyne z Taitovy domněnky pro redukované
  alternující diagramy. Pro k = 2 diagram redukovaný není (např. σ₁σ₂⁻¹ je triviální uzel); v limitě nevadí.
- Pro konečné články je konvergence V/c pomalá: dvoumůstkové V/c = 1,627 při k = 18 (V ≈ D*·c − 6,7),
  uzávěry copů V/c ≈ D* − 17/k².

### 3. Limita

- Periodická slova, Wynn ε (k ≤ 20, shodně pro 3, 5, 7 členů a pro k ≤ 18): **1,857783175668947**.
- Otevřené řetězce (dvoumůstkové články), (2/3)(E P_{k+2} − E P_k), Wynn: **1,85778317566896**.
- Vlastní enkluze (float `long double`, ne intervalová aritmetika), min sin x·sin y = 0,3639 > 1/3:

| h | oken | dolní | horní | šířka |
|--:|--:|:--|:--|:--|
| 7 | 2¹⁹ | 1,857783139281 | 1,857783513419 | 3,7e-7 |
| 8 | 2²¹ | 1,857783170585 | 1,857783222251 | 5,2e-8 |

  Běh h = 9 byl ukončen časovým limitem prostředí (sdílené CPU) a není zahrnut.
- Autorův interval (1,857783175667; 1,857783175674) i starší (…52140; …84660) obsahují extrapolovanou hodnotu
  a leží uvnitř mé enkluze.
- A posteriori nerovnost $F(w)\le T\le F(w)+\tfrac34\lVert g\rVert^2$ jsem přepočítal ručně (det A = 1,
  minimum kvadratické formy při pevném dx+dy, konkávnost sinu, ∫(1−t)³ = 1/4) – souhlasí; numericky 225 testů bez porušení.
- Existence skoro jisté limity: superaditivita P (šev s w = π) + Kingman + omezené T−P; alternativně
  rovnoměrná lokální aproximace. Hessián −∇²F (v-jednotky) má v optimu spektrum v [2,03; 20,7] ⊂ [1; 49],
  změna jednoho bloku se tlumí faktorem ≈ 0,35 na blok.

### 4. Křivka D*(p), Věta 1, paritní zdroje

- p₀ = 0,890168705003, D*(p₀) = 1,8301357899119, p₁ = 0,784353402952 (vlastní součty, Wynn) – shoda s autorem.
- Numericky D*'' ≥ 0,283 na síti p ∈ [0,02; 0,98]. Analytičnost a důkaz konvexity (§5) jsem neprocházel.
- Věta 1 hrubou silou pro všechna slova sudé délky k ≤ 20: min (n₁A+n₂B−T)/S = 0,034183669980781
  právě na opakováních `1122` (k dělitelné 4), max = 0,090064005657516 na opakováních `12`.
  Autorův certifikát `short.py` proběhl (20 a 13 kol), řádek po řádku jsem ho neauditoval.
- Paritní zdroje (k = 18): η = +1 → 1,859730781, η = −1 → 1,855842997. Ve [studii o entropii](../../experiments/issue-17-entropy-volume/Entropie-a-objem.pdf) vyšlo po zaokrouhlení 1,859731 a 1,855843.

### 5. Rozvinutí (provedeno)

- **Proč má D*(p) minimum uvnitř:** cena osamocené jedničky v moři dvojek δ₁ = 0,13111049525 (0,0656 na přechod);
  poruchově D*'(1) = δ₁ − (v₃ − G) = +0,0321344830, numerická derivace 0,032134483018. Kladná derivace v p = 1
  plus D*(0) > D*(1) dává vnitřní minimum. Analogicky δ₂ = 0,1119656, D*'(0) = −0,619835.
- **Determinantová hustota téhož zdroje:** γ = 0,6730111160 (Ljapunovův exponent), 2πγ/1,5 = 2,8191024;
  poměr objemové a determinantové hustoty → 0,658998 (< 1 v souladu s Burtonovou větou pro dvoumůstkové články).

## Meze kontroly

Dvě extrapolace v poznámce 27 se shodují na 26 desetinných místech. Tento počet míst není dokázán. Nezávislý výpočet konečných period zde pracuje s přesností asi 15–16 míst. Opakování celočíselného výpočtu samo o sobě nedokazuje všechny analytické odhady v oddílech 5–7 ani vztahy k torzi a entropii.

## Verze při původní kontrole z 19. prosince

Python 3.13.18, snappy 3.3.2, spherogram 2.4.1, mpmath, numpy, gcc 13.3.0 (`-O3 -march=native`, x86-64 `long double`).
