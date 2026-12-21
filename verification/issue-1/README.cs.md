# Ověřovací poznámky k issue #1

[English](README.md) · **Česky** · [Issue #1](https://github.com/Softici-cz/hyperbolic-volume/issues/1) · [Návrh](../../research/gauss-volume-review.pdf)

Kontrola návrhu *Hyperbolic volume along typical continued fractions* (revize b2b45ac) provedená s pomocí AI (Claude, 21. prosince 2026). Týká se citovaných vět, dvou normalizací, na kterých stojí $\pi/4$, a numerických tvrzení. V argumentu nenašla mezeru a našla jednu chybu ve skriptu v repozitáři. Nejde o recenzní posudek: důkaz nebyl procházen řádek po řádku a tyto poznámky neviděl žádný matematik.

## Citované věty

| Zdroj | Co tvrdí | Použití v návrhu |
|:--|:--|:--|
| Masai, [arXiv:2108.06059](https://arxiv.org/abs/2108.06059), Cor. 4.7 | Pro jednoznačně ergodickou laminaci dává konvergence v Thurstonově hranici limitu v Bersově hranici pro každý bázový bod. | Odpovídá §3. Jednoznačnou ergodicitu dodává Veechova dichotomie. |
| Tamtéž, Thm. 3.4 | První variace $-\mathrm{Re}\langle q_Y(X),\dot\sigma\rangle$ bez další konstanty. | Odpovídá §4. Věta nezmiňuje holomorfní závislost. Ta je klasický Bersův výsledek a potřebuje vlastní citaci. |
| Tamtéž, Prop. 6.18 | $V_R(b,\psi^{-n}b)/n\to\mathrm{vol}\,M(\psi)$ pro uzavřené plochy rodu aspoň 2. | Odpovídá (2). |
| Tamtéž, Rem. 6.7, Thm. 7.6 | $V_R\ge0$ s rovností jen na diagonále. | Odpovídá minimu, které určuje znaménko v (3). |
| Futer–Kalfagianni–Purcell, [arXiv:math/0612138](https://arxiv.org/abs/math/0612138), Thm. 1.1 | Disjunktní horokoule, sklony delší než $2\pi$, dolní mez s exponentem $3/2$. | Odpovídá (1). |
| Guéritaud, [Geom. Topol. 10](https://msp.org/gt/2006/10-3/gt-v10-n3-p01-s.pdf), Thm. B.1, s. 1278 | $2n\,v_3\le\mathrm{Vol}<2n\,v_8$ pro svazek s $n$ páry slabik. | Dává $T(a,a)<2v_8$ v §6. Numericky $T(900,900)=7{,}327676<2v_8=7{,}327725$. |
| David–Kim–Mor–Shapira, [arXiv:2401.15586](https://arxiv.org/abs/2401.15586), Thm. 1.1–1.2 | Pevný jmenovatel, rovnoměrný nesoudělný čitatel. Četnosti slov i délka dělená $\log q$ konvergují v pravděpodobnosti, s polynomiální mezí na výjimky. | Odpovídá §7 včetně rozvoje, který nekončí jedničkou. |
| Masai–Matsuda, [arXiv:2612.08535](https://arxiv.org/abs/2612.08535), Conj. 7.2 | Omezený rozdíl renormalizovaného objemu a objemu konvexního jádra je pro propíchnuté plochy jen domněnka. | Potvrzuje, proč §2 přechází k uzavřeným nakrytím. |
| Wolpert, [arXiv:math/0508470](https://arxiv.org/abs/math/0508470), §5 | $\omega_{\text{Kähler}}=\tfrac12\sum d\ell\wedge d\tau$ a $\int_{\mathcal M_{1,1}}2\omega_{\text{Kähler}}=\pi^2/6$. | Dává Riemannovu plochu $\pi^2/12$ v §5. |

Loustau–Sanders, věta 5.11, nebyla otevřena. Nahrazuje ji odvození níže.

## Dvě normalizace

**Weilova–Peterssonova plocha.** Gardinerův vzorec $d\ell[\mu]=\tfrac2\pi\mathrm{Re}\int\mu\Theta$ lze ověřit na hyperbolickém válci. V souřadnici $w=\log z$ jde o plochý pás výšky $\pi$ a obvodu $\ell$ s $\Theta=dw^2$. Protažení $v\mapsto(1+\varepsilon)v$ má $\mu=-\varepsilon/2$ a mění $\ell$ o $-\varepsilon\ell$, jak vzorec předpovídá. Jednotkový smyk má $\mu=i/(2\pi)$ a stejné párování s $\Theta$ jako $(i/\pi)\rho^{-2}\bar\Theta$, takže twistové pole je $t=\tfrac i2\,\mathrm{grad}\,\ell$. Riemannova plošná forma je tedy $\tfrac12\,d\ell\wedge d\tau$. McShaneova identita dává $\int d\ell\,d\tau=\int_0^\infty 2\ell/(1+e^\ell)\,d\ell=\pi^2/6$ přes modulární kvocient, plocha je proto $\pi^2/12$. To souhlasí s Wolpertem. Po vydělení hyperbolickou plochou $\pi/3$ vyjde $\pi/4$.

**Rovnice (3).** Ahlfors a Weill dávají pro Schwarzián $\varphi$ Beltramiho koeficient $\mu(z)=-2y^2\varphi(\bar z)$. To je v souladu s derivací Bersova vnoření $-\tfrac6\pi\int\mu(\zeta)(\zeta-z)^{-4}$ a s reprodukční konstantou $12/\pi$. Schwarzián tedy odpovídá na duální diferenciál s faktorem $1/2$. S koeficientem jedna v první variaci vychází $|D_1D_2W[e,e]|=\tfrac12h_m$. Koeficient jedna spolu s Nehariho mezí $3/2$ dává také konstanty $3\pi|\chi|$ Kojimy a McShanea a $3\sqrt{\pi(g-1)}$ Schlenkera.

Jeden bod zůstává otevřený. Poznámka 15 v [arXiv:1503.07981](https://arxiv.org/abs/1503.07981) uvádí Hessián na Bersově řezu jako $1/8$ Weilovy–Peterssonovy metriky v tenzorové normalizaci. Tuto konvenci se nepodařilo jednoznačně převést. Experiment jinou mocninu dvojky ve výsledné konstantě vylučuje.

## Numerické kontroly

[angle_model.py](angle_model.py) implementuje vrstvený úhlový model z §6 jen podle návrhu, pomocí SciPy a bez kódu z `gauss_volume.c`.

| Kontrola | Výsledek | Soubory |
|:--|:--|:--|
| Model proti `gv word` na čtyřech slovech | Shoda na 9 míst | [cut_check.py](cut_check.py) · [výstup](cut_check.txt) |
| Odhad (5) na 400 náhodných tazích krátkých slov | $\max(P(uv)-P(u)-P(v))=3{,}77$, $\max(T-P)=3{,}63$, minimum 0, proti $C=27{,}06$ | tamtéž |
| $T-P$ na šesti Gaussových slovech délky 10 | 1,25 až 2,40 | [gauss_words.py](gauss_words.py) · [výstup](gauss_words.txt) |
| $2P$ proti SnapPy pro devět slov, jedno liché délky | Shoda na $3\cdot10^{-11}$ pro článek s determinantem $q'$ | [link_check.py](link_check.py) · [výstup](link_check.txt) |
| $\mathrm{Lip}(Lf)\le\tfrac78\mathrm{Lip}(f)$ v §8 | Největší poměr 0,757 na 360 testovacích funkcích. Sedí i analytický odhad $5/8+1/4$. | [transfer_check.py](transfer_check.py) · [výstup](transfer_check.txt) |
| Řídicí proměnná z §10, semena 617 a 618 | $\beta=0{,}36990072$, rozptyl z 0,73484927 na 0,25688490, snížení o 65,0 % | [control_variate.py](control_variate.py) · [výstup](control_variate.txt) |

Tahy s více než 70 vrstvami se v testu (5) přeskočily. Jde o malé vzorky, které odhady podporují a nic nedokazují. Příkazy a verze knihoven jsou v [anglické verzi](README.md#numerical-checks).

## Oprava kontroly článků ve SnapPy

Skript `experiments/issue-17-entropy-volume/gauss/snappy_check.py` sestavoval článek jako `RationalTangle(p, q').numerator_closure()` pro $p/q'=[0;a_1+1,a_2,\ldots,a_k+1]$. Tento uzávěr má determinant $p$, první cifra tedy vypadla. Pro slovo $(1,1)$ vrací nehyperbolický článek místo osmičkového uzlu. Článek s determinantem $q'$ je `RationalTangle(q', p).numerator_closure()` a ten souhlasí s $2P$ v tabulce výše. Starší `verification/issue-17/snappy_check.py` už tento tvar používal.

| Cifer | Vzorků | Průměr $\mathrm{vol}-2T$ před | Průměr po | Rozsah po | Průměrný objem | Průměr $\pi\ln q'$ |
|--:|--:|--:|--:|:--|--:|--:|
| 20 | 150 | −9,060 | −3,893 | −7,168 až −2,316 | 70,17 | 74,35 |
| 40 | 80 | −9,050 | −4,038 | −7,151 až −2,372 | 144,25 | 146,94 |

[Výstup opravených běhů](snappy_link.txt). Matematického tvrzení se chyba netýká, rozdíl je omezený v obou případech. Oba Gaussovy README nyní uvádějí opravené průměry.

## Neověřeno

- Spojitost $B$ v §3 při pohybu obou konců, nad rámec Corollary 4.7.
- §9, který byl čten jen jako náčrt.
- Převod konvencí u (3) popsaný výše. To je první bod pro specialistu.
