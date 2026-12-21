# Ověřovací poznámky k issue #1

[English](README.md) · **Česky** · [Issue #1](https://github.com/Softici-cz/hyperbolic-volume/issues/1) · [Návrh](../../research/gauss-volume-review.pdf)

[První kontrola](https://github.com/Softici-cz/hyperbolic-volume/issues/1#issuecomment-7900933185) revize b2b45ac s pomocí Claude odhalila prohozené argumenty ve výpočtu ve SnapPy a otevřela otázku normalizace v rovnici (3). Druhá pracovní verze obsahuje opravu a navazující kontrolu s pomocí ChatGPT. **Přesná hodnota stále čeká na nezávislé odborné posouzení.** Pro porovnání jsou k dispozici [původní skripty a výsledky](https://github.com/Softici-cz/hyperbolic-volume/tree/41fc67e3cf4d52e42941b9347874519b5b7446ed/verification/issue-1).

## Citované věty

| Zdroj | Co tvrdí | Použití v návrhu |
|:--|:--|:--|
| Masai, [arXiv:2108.06059](https://arxiv.org/abs/2108.06059), Cor. 4.7 | Pro jednoznačně ergodickou laminaci dává konvergence v Thurstonově hranici limitu v Bersově hranici pro každý bázový bod. | Odpovídá §3. Jednoznačnou ergodicitu dodává Veechova dichotomie. |
| Tamtéž, Thm. 3.4 | První variace $-\mathrm{Re}\langle q_Y(X),\dot\sigma\rangle$ bez další konstanty. | Popisuje reálné párování v §4. Holomorfní závislost plyne zvlášť z vlastností Bersova vnoření. |
| Tamtéž, Prop. 6.18 | $V_R(b,\psi^{-n}b)/n\to\mathrm{vol}\,M(\psi)$ pro uzavřené plochy rodu aspoň 2. | Odpovídá (2). |
| Tamtéž, Rem. 6.7, Thm. 7.6 | $V_R\ge0$ s rovností jen na diagonále. | Odpovídá minimu, které určuje znaménko v (3). |
| Futer–Kalfagianni–Purcell, [arXiv:math/0612138](https://arxiv.org/abs/math/0612138), Thm. 1.1 | Disjunktní horokoule, sklony delší než $2\pi$, dolní mez s exponentem $3/2$. | Odpovídá (1). |
| Guéritaud, [Geom. Topol. 10](https://msp.org/gt/2006/10-3/gt-v10-n3-p01-s.pdf), Thm. B.1, s. 1278 | $2n\,v_3\le\mathrm{Vol}<2n\,v_8$ pro svazek s $n$ páry slabik. | Dává $T(a,a)<2v_8$ v §6. Numericky $T(900,900)=7{,}327676<2v_8=7{,}327725$. |
| David–Kim–Mor–Shapira, [arXiv:2401.15586](https://arxiv.org/abs/2401.15586), Thm. 1.1–1.2 | Pevný jmenovatel, rovnoměrný nesoudělný čitatel. Četnosti slov i délka dělená $\log q$ konvergují v pravděpodobnosti, s polynomiální mezí na výjimky. | Odpovídá §7 včetně rozvoje, který nekončí jedničkou. |
| Masai–Matsuda, [arXiv:2612.08535](https://arxiv.org/abs/2612.08535), Conj. 7.2 | Omezený rozdíl renormalizovaného objemu a objemu konvexního jádra je pro propíchnuté plochy jen domněnka. | Potvrzuje, proč §2 přechází k uzavřeným nakrytím. |
| Wolpert, [arXiv:math/0508470](https://arxiv.org/abs/math/0508470), §5 | $\omega_{\text{Kähler}}=\tfrac12\sum d\ell\wedge d\tau$ a $\int_{\mathcal M_{1,1}}2\omega_{\text{Kähler}}=\pi^2/6$. | Dává Riemannovu plochu $\pi^2/12$ v §5. |

[Loustau a Sanders](https://brice.loustau.eu/ressources/BiLagrangian.pdf) uvádějí holomorfní vnoření v §4.5 u rovnice (10) a jeho derivaci v počátku ve větě 5.11. Duální metrika v §4.3 určuje druhou mocninu normy použitou v rovnici (3).

## Dvě normalizace

**Weilova–Peterssonova plocha.** Gardinerův vzorec $d\ell[\mu]=\tfrac2\pi\mathrm{Re}\int\mu\Theta$ lze ověřit na hyperbolickém válci. V souřadnici $w=\log z$ jde o plochý pás výšky $\pi$ a obvodu $\ell$ s $\Theta=dw^2$. Protažení $v\mapsto(1+\varepsilon)v$ má $\mu=-\varepsilon/2$ a mění $\ell$ o $-\varepsilon\ell$, jak vzorec předpovídá. Jednotkový smyk má $\mu=i/(2\pi)$ a stejné párování s $\Theta$ jako $(i/\pi)\rho^{-2}\bar\Theta$, takže twistové pole je $t=\tfrac i2\,\mathrm{grad}\,\ell$. Riemannova plošná forma je tedy $\tfrac12\,d\ell\wedge d\tau$. McShaneova identita dává $\int d\ell\,d\tau=\int_0^\infty 2\ell/(1+e^\ell)\,d\ell=\pi^2/6$ přes modulární kvocient, plocha je proto $\pi^2/12$. To souhlasí s Wolpertem. Po vydělení hyperbolickou plochou $\pi/3$ vyjde $\pi/4$.

**Rovnice (3).** Ahlfors a Weill dávají pro Schwarzián $\varphi$ Beltramiho koeficient $\mu(z)=-2y^2\varphi(\bar z)$. To je v souladu s derivací Bersova vnoření $-\tfrac6\pi\int\mu(\zeta)(\zeta-z)^{-4}$ a s reprodukční konstantou $12/\pi$. Schwarzián tedy odpovídá na duální diferenciál s faktorem $1/2$. S koeficientem jedna v první variaci vychází $|D_1D_2W[e,e]|=\tfrac12h_m$. Koeficient jedna spolu s Nehariho mezí $3/2$ dává také konstanty $3\pi|\chi|$ Kojimy a McShanea a $3\sqrt{\pi(g-1)}$ Schlenkera.

**Bersův řez a oba konce.** Na [druhé čtení](https://github.com/Softici-cz/hyperbolic-volume/issues/1#issuecomment-7902074507) a [issue #3](https://github.com/Softici-cz/hyperbolic-volume/issues/3) navazuje ve třetí verzi [samostatný výpočet](../../research/hessian-normalization.pdf) se [zdrojovým souborem](../../research/hessian-normalization.tex). Označme $B=\int|\mu|^2\,dA_h$ druhou mocninu normy při křivosti $-1$. Druhá mocnina normy odpovídající změny metriky při párování plnou stopou je $8B$. Rovnice (3) předpovídá na řezu Hessian $B/2$. Rozdíl tečných vektorů obou konců je na řezu $u$. Pro dvojici $(u,-u)$ je rozdíl $2u$, čímž se druhá mocnina normy rozdílu zvětší čtyřikrát.

**Otevřená otázka.** [Guillarmou, Moroianu a Schlenker, tvrzení 7.1](https://www.imar.ro/~sergium/fisiere/renormvolume.pdf#page=43) uvádějí koeficient $1/8$. Při párování plnou stopou z §2 naznačují rovnice (63) a výpočet obsahu v dodatku koeficient $1/16$. Také [Moroianu, poznámka 14](https://www.imar.ro/~sergium/fisiere/hessian.pdf#page=12) uvádí $1/8$. Pro shodu by druhá mocnina normy z této poznámky musela na řezu v našem značení odpovídat $4B$. Tento převod i použití rovnice (21) na obou koncích je ještě třeba nezávisle ověřit. Výpočet sám o sobě nedokládá chybu v citovaných pracích.

## Numerické kontroly

Pro sedmice je rozpětí [osmi řádků výstupu](../../experiments/issue-17-entropy-volume/gauss/sensitivity.txt) rovno $8{,}20\cdot10^{-6}$. Odpovídá přibližně 12,6násobku původní směrodatné chyby podle metody jackknife. Řádky sdílejí data. [Popis experimentu](../../experiments/issue-17-entropy-volume/gauss/README.cs.md) rozebírá také samostatný menší běh a meze tohoto srovnání.

[angle_model.py](angle_model.py) implementuje vrstvený úhlový model z §6 jen podle návrhu, pomocí SciPy a bez kódu z `gauss_volume.c`.

| Kontrola | Výsledek | Soubory |
|:--|:--|:--|
| Porovnání modelu s programem gv na čtyřech slovech | Absolutní odchylka pod $10^{-8}$ | [cut_check.py](cut_check.py) · [výstup](cut_check.txt) |
| Odhad (5) na 400 tazích | 378 řezů v rozmezí 0,792768–3,629372. Z toho 202 sudých cyklů v rozmezí 1,014942–3,632385. Vše v mezích od 0 do $C\approx27{,}05788$. | Stejný test |
| $T-P$ pro šest prefixů délky 10 při rovnoměrné volbě $x$ | 1,25 až 2,40 při omezení cifer na 12 | [gauss_words.py](gauss_words.py) · [výstup](gauss_words.txt) |
| $2P$ proti SnapPy pro devět slov včetně jednoho liché délky | Oba uzávěry souhlasí s $2P$ s odchylkou pod $10^{-8}$ | [link_check.py](link_check.py) · [výstup](link_check.txt) |
| Přenosový operátor v §8 | Největší naměřený poměr na 331 testech byl 0,757078 při mezi $7/8$ | [transfer_check.py](transfer_check.py) · [výstup](transfer_check.txt) |
| Řídicí proměnná z §10, semena 617 a 618 | $\beta=0{,}36990072$, rozptyl z 0,73484927 na 0,25688490, snížení o 65,0 % | [control_variate.py](control_variate.py) · [výstup](control_variate.txt) |

Test řezů vynechal 22 tahů s více než 70 vrstvami. Původní skript nastavil počáteční minimum na nulu a přijímal i výsledky neúspěšné optimalizace. Nová verze ošetřuje jednotlivé bloky přesně, počítá Lobačevského funkci přes dilogaritmus, používá analytický gradient a ověřuje přípustnost i konvergenci. Tabulka uvádí naměřené krajní hodnoty z nového běhu. U všech 667 různých slov s alespoň dvěma bloky vyšel rozdíl mezi $2P$ a objemem ze SnapPy menší než $10^{-7}$. Rozšířený test připouští i řešení se záporně orientovanými čtyřstěny. Test devíti příkladů vyžaduje kladnou orientaci.

Test přenosového operátoru používá 300 trigonometrických funkcí, 30 funkcí s absolutní hodnotou a jednou identitu. Původně se identita opakovala třicetkrát. Zbývající pravděpodobnost za 20 000 větvemi se přiřadí bodu nula, aby se zachovaly konstantní funkce. [Příkazy a verze knihoven](README.md#reproduction) jsou v anglické verzi.

## Oprava kontroly článků ve SnapPy

Skript `experiments/issue-17-entropy-volume/gauss/snappy_check.py` sestavoval článek jako `RationalTangle(p, q').numerator_closure()` pro $p/q'=[0;a_1+1,a_2,\ldots,a_k+1]$. Tento uzávěr má determinant $p$, první cifra tedy vypadla. Pro slovo $(1,1)$ vrací nehyperbolický článek místo osmičkového uzlu. Článek s determinantem $q'$ je `RationalTangle(q', p).numerator_closure()` a ten souhlasí s $2P$ v tabulce výše. Starší `verification/issue-17/snappy_check.py` už tento tvar používal.

| Cifer | Vzorků | Průměr $\mathrm{vol}-2T$ před | Průměr po | Rozsah po | Průměrný objem | Průměr $\pi\ln q'$ |
|--:|--:|--:|--:|:--|--:|--:|
| 20 | 150 | −9,060 | −3,893 | −7,168 až −2,316 | 70,17 | 74,35 |
| 40 | 80 | −9,050 | −4,038 | −7,151 až −2,372 | 144,25 | 146,94 |

[Výsledky opravených běhů](snappy_link.txt). Oprava se týká srovnání objemů článků. Výpočet objemu svazku, odhad rozptylu při pevném počtu cifer a geometrický odhad pro řezy na tomto skriptu nezávisejí.

## Otázky pro odbornou kontrolu

- **§3.** Prověřit přechod k pohyblivým koncovým bodům pomocí Lipschitzova odhadu nezávislého na poloze bodu v minulosti.
- **§4 a §11.** Porovnat reálné párování, tenzorovou normu a člen druhého řádu ve výpočtu obsahu.
- **§8 a §9.** Prověřit stejnoměrnou chybu martingalové aproximace, dolní mez rozptylu a odhad totální variace pro oddělené bloky. Rozptyl při pevném jmenovateli zůstává otevřený.
