# Gaussovy cifry, objem na cifru a délka geodetiky

[English](gauss-limit.md) · **Česky** · [Experiment](README.cs.md) · [Přehled projektu](../../../README.cs.md)

Doplněk k [experimentu s Gaussovými ciframi](README.cs.md). Důkaz níže se týká existence limity a její normalizace. Rovnost $V_G=\pi^3/(24\log 2)$ zůstává hypotézou.

## Tvrzení

Nechť $x=[0;a_1,a_2,\ldots]$ má Gaussovu míru $d\mu=dx/((1+x)\log 2)$ na $(0,1)$. Pro sudé $k\ge 2$ nechť $T_k$ je objem svazku s vláknem jednou propíchnutého toru a monodromií $L^{a_1}R^{a_2}\cdots R^{a_k}$ ve značení poznámky 27. Nechť $2P_k$ je objem doplňku dvoumůstkového článku se zlomkem $[a_1+1,a_2,\ldots,a_k+1]$, kde je první i poslední cifra zvýšena o jednu. Pro $k=2$ jde o $[a_1+1,a_2+1]$. Křivost je $-1$.

Pro skoro každé $x$ vzhledem ke Gaussově i Lebesgueově míře platí

$$
\lim_{k\to\infty,\ k\text{ sudé}}\frac{T_k}{k}
=\lim_{k\to\infty,\ k\text{ sudé}}\frac{P_k}{k}=V_G
$$

s deterministickým $V_G$. Pro každé sudé $m\ge 2$ platí

$$
\frac{\mathbb E_\mu P_m}{m}\le V_G\le
\frac{\mathbb E_\mu P_m}{m}+\frac{5v_3+6v_8}{m},
$$

kde $v_3$ a $v_8$ jsou objemy pravidelného ideálního čtyřstěnu a osmistěnu. Mez je konzervativní. Nezdůvodňuje počet číslic v numerickém experimentu.

## Řez mezi bloky libovolné délky

Použijeme [Guéritaudovu a Futerovu parametrizaci](https://msp.org/gt/2006/10-3/gt-v10-n3-p01-s.pdf), tabulku 1, §6 a dodatek A. Každý blok začíná vrstvou $H$ a pokračuje $a_j-1$ vrstvami $N$. Parametry vrstev i úhly dělíme $\pi/2$. Pro trojici po sobě jdoucích parametrů $(u,v,w)$ v $[0,1]$ mají úhly prostřední vrstvy až na pořadí tvar

```math
\begin{aligned}
H &: (u+v-w,\ w+v-u,\ 2-2v),\\
N &: (u+w,\ 2v-u-w,\ 2-2v).
\end{aligned}
```

Přípustnost znamená nezápornost. Objem vrstvy je nezáporná konkávní funkce jejích úhlů spojitá až na hranici. Cyklické maximum součtu je $T_k$. Po vynechání vrstvy $H$ v místě řezu a zafixování jejího parametru na 1 na obou koncích je maximum $P_k$. Vynechanou vrstvu lze vložit zpět jako plochou, protože $|u-w|\le 1$. Totéž platí při několika řezech.

**Objem uvnitř jednoho bloku.** Součet objemů všech vrstev $N$ mezi dvěma po sobě jdoucími vrstvami $H$ nepřesáhne $v_8$, ať má blok jakoukoli délku $a$. Stačí řetězec parametrů mezi oběma vrstvami $H$ doplnit zrcadlenou kopií zpět do začátku. V obou vrstvách $H$ jsou sousední parametry nyní stejné, a tedy přípustné. Vrstvy $N$ přispívají dvakrát stejným objemem. Celý součet je nejvýše $T(a,a)<2v_8$ podle věty B.1 uvedené práce.

**Současné řezy.** Rozdělme cyklus na $r$ dílů $I_j$ sudé kladné délky a označme $P(I_j)$ otevřená maxima. Platí

$$
0\le T_k-\sum_{j=1}^r P(I_j)\le r C,\qquad C=5v_3+6v_8.
$$

Dolní mez plyne z vložení plochých vrstev. Pro horní vezměme optimální cyklické parametry $b_i$ a změňme je na $b'_i=(1-\lambda_i)b_i+\lambda_i$. Na vrstvách $H$ položme $\lambda_i=(2/3)^{d_i}$, kde $d_i$ je nejkratší vzdálenost k řezu počítaná v blocích. Na všech vrstvách $N$ jednoho bloku použijme větší z vah jeho dvou krajních vrstev $H$. Na řezech pak $b'_i=1$.

Pro střední vrstvu $i$ je nová trojice úhlů konvexní kombinací původních úhlů s vahou $1-\lambda_i$ a pomocných úhlů s vahou $\lambda_i$. Pomocné úhly vzniknou dosazením středního parametru 1 a sousedních hodnot

$$
u_j=1+(\lambda_j/\lambda_i-1)(1-b_j),\qquad j=i\pm1.
$$

U vrstvy $N$ leží obě hodnoty v $[0,1]$, takže pomocné úhly jsou nezáporné. U vrstvy $H$ leží obě v $[2/3,3/2]$, neboť poměr sousedních vah je v tomto intervalu. Rozdíl hodnot má velikost nejvýše $5/6$, což pro nezápornost úhlů stačí. Pomocné hodnoty zde slouží pouze k výpočtu úhlů jedné vrstvy. Všechny skutečné nové parametry $b'_i$ jsou v $[0,1]$.

Konkávnost omezuje ztrátu v každé vrstvě její původní hodnotou násobenou $\lambda_i$. Pro jediný řez se váhy na vrstvách $H$ sečtou nejvýše na $1+2\sum_{d\ge1}(2/3)^d=5$. Součet vah bloků, počítaných každá jen jednou pro všechny vrstvy $N$ uvnitř, je nejvýše $2\sum_{d\ge0}(2/3)^d=6$. Pro více řezů je maximum jednotlivých vah nejvýše jejich součet. Každá vrstva $H$ má objem nejvýše $v_3$, pro vrstvy $N$ použijeme odhad zrcadlením. Tím je mez dokázána.

## Ergodický průměr

Fixujme sudé $m$ a rozdělme cyklus na $b=\lfloor k/m\rfloor$ dílů délky $m$ a případný zbytek sudé délky menší než $m$. Zprůměrujme odhad přes všech $k$ možných začátků. Cyklické maximum se rotací nemění. Součet za celé díly je v průměru $b$ krát průměr $P$ přes všechna cyklická okna délky $m$. Zbytek přispěje nejvýše $m v_8$ díky větě B.1 a vložení ploché vrstvy.

Po vydělení $k$ přejděme k limitě. Nejvýše $m-1$ oken překračuje konec slova. Funkce $P_m$ je omezená hodnotou $m v_8$, takže Birkhoffova věta pro [ergodické Gaussovo zobrazení, věta 4.2.1](https://webspace.science.uu.nl/~kraai101/LectureNotesMM-2.pdf#page=68) dává skoro jistě

$$
\frac{\mathbb E_\mu P_m}{m}
\le \liminf \frac{T_k}{k}
\le \limsup \frac{T_k}{k}
\le \frac{\mathbb E_\mu P_m+C}{m}.
$$

Průnik těchto tvrzení přes sudá $m$ má stále plnou míru. Šířka deterministických intervalů jde k nule. Odhad s jediným řezem přenáší limitu na $P_k/k$. Nekonečná střední hodnota samotné cifry tomuto argumentu nevadí.

## Co znamená hypotéza s číslem π

Označme $q_k$ jmenovatel $[0;a_1,\ldots,a_k]$ a $\lambda$ větší vlastní číslo monodromie. Pro $`M(a)=\left(\begin{smallmatrix}a&1\\1&0\end{smallmatrix}\right)`$ platí $M(a)M(b)=L^a R^b$. Levý horní prvek součinu je $q_k$ a ostatní prvky jej nepřesahují. Proto $q_k\le\lambda\le 2q_k$. Zvýšením obou krajních cifer o jednu se jmenovatel změní na $q'_k\in[q_k,4q_k]$, protože každý měněný faktor vzroste po složkách nejvýše dvojnásobně. Z [Lévyho věty, tvrzení 4.2.1](https://webspace.science.uu.nl/~kraai101/LectureNotesMM-2.pdf#page=70) tedy plyne

$$
\frac{\log \lambda}{k},\quad\frac{\log q_k}{k},\quad\frac{\log q'_k}{k}
\longrightarrow \frac{\pi^2}{12\log 2}.
$$

Položme $L_0=\pi^2/(12\log 2)$ a $\ell=2\log\lambda$. Pro skoro každé výchozí číslo a sudé délky prefixů dostáváme z limity pro délku a z odhadu pro jeden řez $0\le T_k-P_k\le C$ vztahy

$$
\frac{T_k}{\ell}\to\frac{V_G}{2L_0},
\qquad
\frac{2P_k}{\log q'_k}\to\frac{2V_G}{L_0}.
$$

Dosazením hypotézy $V_G=\pi^3/(24\log 2)$ bychom dostali v prvním případě $\pi/4$ a ve druhém $\pi$. Obě předpovědi vycházejí ze stejné navržené hodnoty. Rovnoměrná volba nesoudělného čitatele při pevném jmenovateli vyžaduje samostatný argument, který rozebírá §7 [pracovní verze](../../../research/gauss-volume-review.pdf).
