[[Estadistica Descriptiva]]

$\newcommand{\combinat}[2]{\begin{pmatrix} {#1} \\ {#2} \end{pmatrix}}$
Una variable aleatoria es una función que transforma un espacio muestral en cantidades numéricas regida por factores en los que interviene el azar.

**Función de distribución de probabilidad discreta** “$fdp$”
La $fdp$ de una variable aleatoria describe como se distribuyen las probabilidades de cada valor de la variable aleatoria.

Condiciones:
* $P(x=x)=p(x) \geq 0$ 
*  $\sum p(x)=1$ 

Experimento aleatorio: Lanzar tres monedas y sea $X$ la variable aleatoria que representa el numero de soles.

“$S$"$=2³=8$

![[Variables aleatorias discretas-20240925073304512.png|607]]

|       |    $fdp$    |      |
| :---: | :---------: | :--: |
|   x   | Frecuencias | P(x) |
|   0   |      1      | 1/8  |
|   1   |      3      | 3/8  |
|   2   |      3      | 3/8  |
|   3   |      1      | 1/8  |
| Total |      8      | 8/8  |

**Valor esperado (Media)**
Es una medida de localización central de la variable aleatoria.
$$E[X]=\mu = \sum x \ p(x)$$
$x$ → Valor de x
$p(x)$ → Valor de probabilidad de x

**Varianza:**
Proporciona la variabilidad o dispersion de los valores de la variable aleatoria con respecto a la media.
$$V[X]=\sigma²=\sum(x-\mu)² \ p(x)$$

**Ejemplo:** Considere la $fdp$ para el numero de automobiles vendidos por día.

| X     | $p(x)$ |
| ----- | ------ |
| 0     | 0.18   |
| 1     | 0.39   |
| 2     | 0.24   |
| 3     | 0.14   |
| 4     | 0.04   |
| 5     | 0.01   |
| Total | 1      |
x = Numero de carros vendidos

a) Verificar que es una $fdp$
* Si porque las probabilidades son positivas y suman 1 en total.

b) Graficar



3.- Para cada una de las funciones dadas conteste los incisos siguientes.

1. Verifique si es una función de distribución de probabilidad y trace su gráfica.
    
2. Obtenga la función de distribución de probabilidad acumulada y trace su gráfica.
    
3. Obtenga la función generadora de momentos.
    
4. Calcula el valor esperado, desviación estándar, coeficiente de asimetría y curtosis de la variable aleatoria a partir de la fgm.
    
    1. Suponga que las probabilidades de los valores de X son: $P(X=-2)=.4$, $P(X=0)=.1$, $P(X=1)=.3$, $P(X=4)=.2$
    2. Sea Y tiene la función de probabilidad dada por: $p(x) = \frac{ \begin {pmatrix} 2 \\ x \end{pmatrix} \begin {pmatrix} 4 \\ 3-x \end{pmatrix}}{\begin {pmatrix} 6 \\ 3 \end{pmatrix}}$

![[Variables aleatorias discretas-20240930072859764.png]]

Calculo de probabilidades:
$P(a < X \leq b)=F(b)-F(a)$
$P(a < X \leq b)=F(b)-F(a-1)$
$P(a < X \leq b)=F(b-1)-F(a-1)$
$P(a < X \leq b)=F(b-1)-F(a)$

$P(X > b)=1-F(b)$
$P(X \leq b)=1-F(b-1)$
$P(X = b)=1-F(b)$

Sea $X$ una variable aleatoria, el r-ésimo momento de $X$, denotado por $\mu^{'}_r$ esta definido de la siguiente manera:
$$\mu^{'} = r=E[X^{r}]= \sum\limits {x^rp(X=x)}$$

$\mu^{'}_{1} = \mu =0(\frac{4}{20})+1(\frac{12}{20})+2(\frac{4}{20})$

$\mu^{'}_{2} = E[X²] =0²(\frac{4}{20})+1²(\frac{12}{20})+2²(\frac{4}{20})=\frac{28}{20}$

$\mu^{'}_{3} = E[X³] =0³(\frac{4}{20})+1³(\frac{12}{20})+2³(\frac{4}{20})=\frac{44}{20}$

$\mu^{'}_{4} = E[X⁴] =0⁴(\frac{4}{20})+1⁴(\frac{12}{20})+2⁴(\frac{4}{20})=\frac{76}{20}$


Momento central: Sea $X$ una variable aleatoria, el r-ésimo momento central de $X$ con respecto a su media $\mu$ es:
$$\mu_{r} =E[X-\mu^r]= \sum\limits {(x-\mu)^rp(X=x)}$$

$$\mu_{1} =0$$

$\mu_{2} =E[X-\mu^2]= (0-1)²(\frac{4}{20})+(1-1)²(\frac{12}{20})+(2-1)²(\frac{4}{20})=\frac{8}{20}$

$\mu_{3} =E[X-\mu^3]= (0-1)³(\frac{4}{20})+(1-1)³(\frac{12}{20})+(2-1)³(\frac{4}{20})=0$

$\mu_{4} =E[X-\mu^4]= (0-1)⁴(\frac{4}{20})+(1-1)⁴(\frac{12}{20})+(2-1)⁴(\frac{4}{20})=\frac{8}{20}$

## **Factores de forma**
**a) Coeficiente de sesgo:**  es una medida de asimetria de una distribución de probabilidad con respecto a su dispersion:
$$\alpha_3=\frac{\mu_3}{(\mu_2)^{3/2}}$$

**Asimetria:**
![[Variables aleatorias discretas-20241002071337951.png]]

**b) Curtosis:** Es una medida de qué tan puntiaguda es la distribución de probabilidad:
$$\alpha_4=\frac{\mu_4}{\mu²^{2}}$$

![[Variables aleatorias discretas-20241002071857334.png|564]]
$\qquad \qquad \qquad \alpha_{4}>3 \qquad \qquad \qquad \alpha_{4}=3 \qquad \qquad \qquad \alpha_{4}<3$


**Ejemplo:**
a) Coeficiente de sesgo: $\alpha_{3}=\frac{\mu_3}{\mu_2}=\frac{0}{(\frac{8}{20})^{\frac{3}{2}}}=0$
$\alpha_{3=0}$ así que es una distribución simétrica

b)Curtosis: $\alpha_4=\frac{\mu_4}{\mu_3}=\frac{\frac{8}{20}}{(\frac{8}{20})²} =2.55 < 3$
* La $fdp$ es platicurtica

a) **Media** = E[X] → Medida de localización
b) **Varianza** =$v(x)$= $\sigma²$ → Indica dispersion

*Nota*: Los momentos centrales tambien pueden obtenerse apartir de 2 momentos
$$\mu_{r} = \sum_{i=0}^r {(-1)^{i} \begin {pmatrix} r \\ i \end{pmatrix}\mu^{i} \ \mu^{'}_{r-i}}$$
$(-1)⁰ \begin {pmatrix} 2 \\ 0 \end{pmatrix} \mu⁰ \mu^{'}_{2-0}+(-1)¹\begin {pmatrix} 2 \\ 1 \end{pmatrix} \mu \mu^{'}_{2-1}+(-1)²\begin {pmatrix} 2 \\ 2 \end{pmatrix} \mu² \mu^{'}_{2-2}=\mu^{'}_2-2\mu²+\mu²$
$= \mu^{'}_2-\mu²$
$= \mu_2=\frac{28}{20}-1^2=\frac{28}{20}-\frac{20}{20}=\frac{8}{20}$

$(-1)⁰ \begin {pmatrix} 3 \\ 0 \end{pmatrix} \mu⁰ \mu^{'}_{3-0}+(-1)¹\begin {pmatrix} 3 \\ 1 \end{pmatrix} \mu \mu^{'}_{3-1}+(-1)²\begin {pmatrix} 3 \\ 2 \end{pmatrix} \mu² \mu^{'}_{3-2}\mu^{'}_3-2\mu²+\mu²+(-1)²\begin {pmatrix} 3 \\ 3 \end{pmatrix} \mu² \mu^{'}_{3-3}$
$=0$

**EJEMPLO:** Se revisan 10 transmisores de la pila de componentes y se revisa si tienen defectos. A lo largo del tiempo, solo el $2$% de las transmisiones tienen defectos .
a) ¿Cual es la probabilidad de encontrar exactamente una transmisión con defectos?
$x =$ numero de transmisiones con defectos
$P(X=1)$

Parámetros:
$P (X = x) = \begin {pmatrix} N \\ x \end{pmatrix}p^x(1 − p)^{N-x}$
$N=10$
$P=0.02$
![[Variables aleatorias discretas-20241007072804450.png]]

**10-3 Función generadora de momentos fgm**

Sea X una variable aleatoria con fdp $p(X=x)$, la fgm de X es el valor esperado de $e^{tX}$, si existe para cada valor de t en algun intervalo -$h < t< h ; h>0$ esto es 
$$
m_{X}(t)E[e^{tX}]=\sum\limits_{x}e^{tx}p(X=x)

$$
En base a los datos pasados

| x   | P(X:x) |
| --- | ------ |
| 0   | 4/20   |
| 1   | 12/20  |
| 2   | 4/20   |
$\alpha_{3}=0$
$\alpha_4=\frac{5}{2}=2.5$ es platicurtica 
Momentos de una variable aleatoria
$\mu_1'= 1$
$\mu_2'= \frac{7}{5}$
$\mu_3'= \frac{11}{5}$
$\mu_4'= \frac{19}{5}$
Momentos centrales
$\mu_1=E[(X-\mu)^1]=0$
$\mu_2= \frac{2}{5}$
$\mu_3= 0$
$\mu_4=E[(x-\mu)^4]=\frac{2}{5}$

**Función generadora de momentos**
$$
E[e^{tx}]=e^{t0}(4/20)+e^{t1}(12/20)+e^{t2}(4/20)=4/20+12e^t/20+e^{2t}4/20
$$
Observaciones
1. SI la fgm existe entonces es unica y ademas determina por completo la distrbucion de la variable aleatoria X.
2. SI dos variablers aleatoraias tienen la misma fgm entonces tienen la misma distribución de prbabilidad.
3. Si la fgm existe entonces $m_X(t)$ puede ser continuamente diferenciables con respecto a t y evaluando en t=0 asegura $m_X(t)$ generara todos los momentos de X alrededor del origen

En general
$$
\dfrac{d^{r}}{dt}m_{X}(t) |_{t=0}= E[X^{r}]=\mu_{r}'
$$
---
**Momentos a partir de la fgm**
$$
\mu_{1}'=E[x']=\dfrac{d^{1}}{dt}m_{X}(t) |_{t=0}=\dfrac{d^{1}}{dt}m_{X}(t)  4/20+12e^t/20+e^{2t}4/20
$$
$$
12e^t/20+2*e^{2t}4/20=12/20\ e^{t}+4/10\ e^{2t}|_{t=0}=12/20+4/10=1
$$
$$
\mu_{2}'=E[x']=\dfrac{d^{2}}{dt}m_{X}(t) |_{t=0}=\dfrac{d}{dt}m_{X}(t)  12/20 \ e^{t} + 4/10 \ e^{2t}=12/20\ e^{t}+8/10\ e^{2t}
$$
$$12/20\ e^{t}+8/10\ e^{2t}|_{t=0}=12/20 + 8/10= \frac{7}{5}$$

$$\mu_{3}'=12/20 \ e^{t}+16/10 \ e^{2t}|_{t=0}=12/20+16/10= \frac{11}{5}$$
$$\mu_{4}'=12/20+32/10= \frac{19}{5}$$
# Propiedades de los valores esperados
1. Sea C una constante
	$E[c]=c$
2. sea aX+b donde a y b son constantes
	$E[aX+b]=aE[X]+b$
3. sean g(x) y h(x) dos funciones
	$E[g(x)+h(x)]=E[g(x)] +E[h(x)]$
# Propiedades de la varianza
1. Sea c una constante
	$V(cX)=c^2V(X)$
2. sea c una constante
	$V(X+c)=V(X) \quad \therefore \quad V(c) = 0$
3. Si $X_{1},X_{2}, \dots, X_{n}$ son variablres aleatorias independientes
	$V\left(\sum\limits_{i=1}^{n} X_i\right)=\sum\limits_{i=1}^{n} V(X_i)$



*Distribución asimétrica positiva*

$P (X = 1) = \begin {pmatrix} 10 \\ 1 \end{pmatrix}0.02^1(1 − 0.02)^{10-1}$
$P (X = 1) = 10*0.02(1 − 0.02)^{9}$

$P (X = 1) = 0.2(0.98)^{9}$

$P (X = 1) = 0.166749$

*b) Calcular valor esperado*
$N * P=10*0.02=0.2$

*c) Desviación Estándar*
$NP(1-p)$
$0.2(1-0.02)=0.2*0.98=0.196=.2$

*d) ¿Cual es la probabilidad de que tenga mas de una transmisión con defectos?*
Casi 0 ya que la probabilidad de 1, 2, 3 es casi 0

$0.817+0.167=0.984$
Complemento de 1- 0.984 = .016
![[Variables aleatorias discretas-20241007074951842.png]]


**Distribuion Poisson:** Sea $X$ una variable aleatoria discreta con $fdp$ Poisson si:
$$P(X=x)=\left\{\begin{aligned}& \dfrac{e^{-\lambda }\lambda^x}{x!} \quad x=0,1,\dots,\infty;\lambda>0\\&0 \quad \text{de otro modo}\end{aligned}\right.$$
$X \sim P(\lambda)$

Objetivo: Determinar la probabilidad de obtener exactamente X ocurrencias en un intervalo de longitud o espacio.

**Ejemplo:** El numero de fallas de un instrumento de prueba de partículas de contaminación en un producto es una variable aleatoria de Poisson con una media de $0.02$ fallas por hora.

*Parámetro*
$\lambda= 0.02$ * 1 Hora = 60 minutos
$x=$ Número de fallas

*a) ¿Cual es la probabilidad de que el instrumento no falle en una corrida de 8 horas?*
$P(X=0)$ 
$\lambda =\frac{0.02*8}{1}=0.16$
$P(X=0)=P(0)=\dfrac{e^{-0.16}\ 0.16⁰}{0!}=0.8521$

*b) Encontrar menos de dos fallas en 10 horas*
$P(X<2) \neq P(X \leq 2)$
$P(X < 2)=P(0)+P(1)$
$\lambda = \frac{10(0.002)}{1}=0.20$
$P(X=0)=\frac{e⁻2 \ 2⁰}{0!}=0.08187$
$P(X=1)=\frac{e⁻2 \ 2¹}{1!}=0.1637$

*c) Al menos una falla en un día*
$P(X \geq 1)=P(1)+P(2)+P(3)....$
$P(X \geq 1)=1-[P(0)]=1-0.687=0.313$
$P(X=0)=\frac{e^{-0.48 \ 0.48⁰}}{0!}=06187$

d) Calcular el valor esperado y la desviación estándar para un periodo de una semana
$E[X]=\lambda * 7 * 24= 0.02*7*24=3.36 \ falla²$
$\sigma²=V(X)=\lambda=3.36 \ falla²$
$\sigma = \sqrt{3.36}=1.83 \ fallas$

Al menos = Por menos

![[Variables aleatorias discretas-20241009075354716.png]]

## Distribución geométrica 
Concepto: Sea X una variable aleatoria con $fdp$  geométrica si:
$$P(X=x)=\left\{\begin{aligned}& p(1-p)^{x-1} \qquad x=1,2,3,\dots\\&0 \quad \text{d. o. m.}\end{aligned}\right.$$
$$0 \leq p \leq 1$$
$$X \sim G(p)$$

$\text{Promedio: } E[X]=\frac{1}{p}$
$\text{Varianza: }V(X)=\frac{1-p}{p²}$
Determinar la probabilidad de que en el n-ésimo ensayo ocurra el primer éxito

Ejemplo: Suponga que la probabilidad de tener un niño (varón) es de 0.4, determina la probabilidad de que:
	a) El cuarto niño de una familia sea su primer hijo.
	b) El séptimo niño de una familia sea su primera hija.
	c) Calcular el valor esperado y la desviación estándar hasta tener el primer hijo.
$P=0.4$  hijo
$P^{C}=0.6$ hija

a) $x:4$
$P(X=4)=0.4(1-0.4)^{4-1}=0.4(0.6)³=0.0864$

b) $x:7$
$P(X=7)=0.6(1-0.6)^{7-1}=0.6(0.4)⁶=0.002457$

c) Valor esperado y la desviación estándar hasta tener el primer hijo (varón)

$\mu=\frac{1}{p}=\frac{1}{0.4}=2.5 \text{ Hijos para el primer varon}$
$\sigma²=\frac{1-p}{p²}=\frac{1-0.4}{0.4²}=3.75 \text{ Hijos para el primer varon²}$
$\sigma=\sqrt{3.75}=1.93 \text{ Hijos para el primer varon}$

![[Variables aleatorias discretas-20241011073526125.png]]


Ejercicio: Modelo Binomial
$n=10 \left\{\begin{aligned}& p=0.2 \\&p=0.5 \\&p =0.95\end{aligned}\right.$

$E[X]=Np$
1. $10*0.2=2$
2. $10*0.5=5$
3. $10*0.95=9.5$

$V[X]=\sigma²=Np(1-p)$
1. $2(1-0.2)=2*0.8=1.6$
2. $5(1-0.5)=5*0.5=2.5$
3. $9.5(1-0.95)=9.5*0.05=0.475$

$\sigma = \sqrt{V[X]}=\sqrt{\sigma²}$
1. $\sqrt{1.6}=1.2649$
2. $\sqrt{2.5}=1.5811$
3. $\sqrt{0.475}=0.6892$

![[Variables aleatorias discretas-20241011075512982.png]]

14-10-24
**Distribucion binomial negativa:** Sea $y$ una variable aleatroria discreta con $P(X=x) \ p(x)$, tendra una distri bucion binomial negativa si:

$$P(X=x)=\left\{\begin{aligned}& \begin {pmatrix} x-1 \\ y-1 \end{pmatrix} p^{r}(1-p)^{x-r} \ x=r, r+1, \dots , 0 \leq p \leq 1 \\&0  \qquad \text{    d.o.m}\end{aligned}\right.$$
$X \sim \beta N(p,r)$

Objetivo: Determinar la probabilidad de que en el n-ésimo $X=x$ ensayo ocurra el r-ésimo exito.

*Nota:* Los supuestos y el valor P son similares a la distribucion binomial

$E[X]=\frac{r}{p}$
$\sigma ²=V[X]=\frac{r(1-p)}{p²}$
$M_x(t)=\frac{pe^t}{1-(1-p)^{e^t}}$
![[Variables aleatorias discretas-20241014072243783.png]]

**Ejemplo:** Considere que la probabilidad es de 0.75 de que una persona crea un rumor acerca de las transgresiones de cierto politico, determine las probabilidades de que:

a) La tercera persona en oír el rumor sea la primera en creerlo; (Geométrica)
$P(X=x)=p(1-p)^{x-1}$
$P(X=3)=0.75(1-0.75)^{3-1}=0.75(.25)²=0.0625*0.75=0.046875$

b) La octava persona en oír el rumor sea la quinta en creerlo.
$P(X=x)=\begin {pmatrix} x-1 \\ y-1 \end{pmatrix} p^{r}(1-p)^{x-r}$
$p=0.75$
$r=5$
$P(X=8)=\begin {pmatrix} 8-1 \\ 5-1 \end{pmatrix} 0.75^{5}(1-0.75)^{8-5}=$
$=35*0.75^{5}(0.25)^{8-5}=35*0.2373*0.0156=0.129776$

c) La decimoquinta persona sea la décima en creerlo
$P(X=x)=\begin {pmatrix} x-1 \\ y-1 \end{pmatrix} p^{r}(1-p)^{x-r}$
$p=0.75$
$r=10$
$P(X=15)=\begin {pmatrix} 15-1 \\ 10-1 \end{pmatrix} 0.75^{10}(1-0.75)^{15-10}=$
$=2002*0.75^{10}(0.25)^{5}=2002*0.05631351*0.00097656=0.11009732$

d) Valor esperado y desviación estándar hasta encontrar la cuarta persona en creerlo
$r=4$
$p=0.75$
$E[X]=\frac{r}{p}=\frac{4}{0.75}=5.33$
$\sigma ²=V[X]=\frac{r(1-p)}{p²}=\frac{4(1-0.75)}{0.75²}=\frac{4*0.25}{0.5625}=\frac{1}{0.5625}=1.77$
$\sigma =\sqrt{1.77}=1.33$

**Distribucion hipergeométrica** 16-10-24: Sea $X$ una variable con $fdp$ hipergeométrica si: 

$$P(X=x)=\left\{\begin{aligned}& \frac{\begin {pmatrix} k \\ x \end{pmatrix}\begin {pmatrix} N-k \\ n-x \end{pmatrix}} {\begin {pmatrix} N \\ n \end{pmatrix}} \qquad x=A \dots , B \\&0  \qquad \qquad \qquad \qquad\text{    d.o.m}\end{aligned}\right.$$


*Objetivo:* Determinar la probabilidad de obtener exactamente $x$ ocurrencias en una muestra de tamaño $n$. Se aplica para muestreos sin remplazo.
$\mu=E[X]=n\frac{K}{N}$
$\sigma²=V[X]=\frac{nK(N-K)(N-n)}{N²(N-1)}$

18. Al poco tiempo de ser puestos en servicio algunos autobuses fabricados por cierta compañía presenta grietas en la parte inferior del bastidor principal. Supongamos que 1 ciudad en particular tiene 20 de estos autobuses y que han aparecido en 8 de ellos. 

a) ¿Cuál es la probabilidad de que en una muestra de 5 exactamente 4 tengan grietas visibles? 

b) ¿Cuál es la probabilidad de que en una muestra de 5 al menos 4 tengan grietas visibles? 

c) ¿Cuál es la probabilidad de que en una muestra de 6 exactamente 3 tengan grietas visibles? d) Calcule el valor esperado y la desviación estándar.

$N=20 \left\{\begin{aligned}& 8 \ dof \\&12 \ sin \ def\end{aligned}\right.$
$n=5$
$k=8$
$x:\text{Numero de autobuces (Con grietas)}$
a) $P(x=4)\frac{\combinat{8}{4} \combinat{12}{5-4}}{\combinat{20}{5}}=0.05417$ 
b) $P(x\geq4)=P(4)+P(5)$
$P(x=5)=\frac{\combinat{8}{5} \combinat{12}{0}}{\combinat{20}{5}}=0.00361$
$P(x \geq 4)=0.05778$

$\mu =E[X]=n\frac{K}{N}=5*\frac{8}{20}=5*(8/20)= 2$
$\sigma²=V[X]=\frac{nK(N-K)(N-n)}{N²(N-1)}=\frac{5*8(20-8)(20-5)}{20^2(5-1)}=0.9732$
