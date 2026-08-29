$\newcommand{\partialdiff}[2]{\dfrac{\partial{#1}}{\partial{#2}}}$

# Ecuaciones Diferenciales

Apuntes de estudio a partir del cuaderno de clase (Unidad 1 a Unidad 4).

---

## Unidad 1: Ecuaciones diferenciales de primer orden

### 1.1 Definición de ecuación diferencial
Una ecuación que contiene derivadas de una o más variables (dependientes) respecto a una o más variables independientes se llama **ecuación diferencial**.

### 1.2 Clasificación de las ecuaciones diferenciales
Se clasifican atendiendo a tres criterios:

**a) Orden** — el orden de la mayor derivada presente en la ecuación.

**b) Tipo**
- **Ecuación diferencial ordinaria (EDO)**: contiene derivadas de una o más variables dependientes respecto a una sola variable independiente.
- **Ecuación diferencial parcial (EDP)**: contiene derivadas parciales de una o más variables dependientes respecto a dos o más variables independientes.

**c) Linealidad** — una ecuación diferencial es **lineal** si tiene la forma
$$
a_n(x)\dfrac{d^ny}{dx^n}+a_{n-1}(x)\dfrac{d^{n-1}y}{dx^{n-1}}+\cdots+a_2(x)\dfrac{d^2y}{dx^2}+a_1(x)\dfrac{dy}{dx}+a_0(x)y=g(x)
$$
Para que sea lineal se requiere que:
1. Todas las derivadas y la variable dependiente tengan exponente 0 o 1 (grado uno, sin productos entre ellas ni dentro de funciones no lineales como $\sin(y)$, $e^y$, etc.).
2. Los coeficientes $a_i$ son funciones **solo** de la variable independiente.
3. $g(x)$ es función solo de la(s) variable(s) independiente(s).

Si no se cumple alguna condición, la ecuación es **no lineal**.

> Ejercicio de clasificación resuelto en clase: una lista de ~10 ecuaciones variadas (ordinarias y parciales, de orden 1 a 3, lineales y no lineales) para practicar la aplicación de los tres criterios anteriores caso por caso.

### 1.3 Soluciones de una ecuación diferencial
**Definición.** Una función $\phi$, definida en un intervalo $I$, que tiene al menos $n$ derivadas continuas en $I$ y que al sustituirse en una ED de orden $n$ reduce a ésta a una identidad, es **solución** de la ecuación en $I$:
$$
F(x,\phi,\phi',\dots,\phi^{(n)})=0 \quad \forall x\in I
$$
- **Intervalo de definición** (validez / existencia / dominio de la solución): el intervalo $I$ donde $\phi$ es solución.
- **Curva solución**: gráfica de una solución $\phi$.

#### Clasificación de las soluciones
Se clasifican según:
- **Forma de representación**: trivial, explícita o implícita.
- **Número de parámetros**: uniparamétrica o $n$-paramétrica.
- **Generalidad**: general o particular.
- **Pertenencia a la familia $n$-paramétrica**: singular o no.

| Tipo | Definición |
|---|---|
| **Trivial** | $\phi(x)=0$ en todo el intervalo $I$. |
| **Explícita** | La variable dependiente se expresa solo en términos de la independiente y constantes: $y=\phi(x)$. |
| **Implícita** | Una relación $G(x,y)=0$ tal que existe al menos una $y=\phi(x)$ que la satisface junto con la ED. |
| **Familia uniparamétrica** | Conjunto de soluciones $G(x,y,c)=0$ con una constante arbitraria. |
| **Familia $n$-paramétrica** | Para una ED de orden $n$, familia $G(x,y,c_1,\dots,c_n)=0$. |
| **Solución general** | Toda solución de la ED en $I$ se obtiene de la familia $n$-paramétrica eligiendo apropiadamente los $c_i$. |
| **Solución particular** | Una solución libre de parámetros arbitrarios (parámetros fijados). |
| **Solución singular** | Solución que **no** se puede obtener fijando un parámetro específico de la familia de soluciones. |

> Nota: una sola ED puede tener un número infinito de soluciones correspondientes a un número limitado de elecciones de parámetros.

### 1.4 Verificar que una función es solución
**Método:** se deriva la función candidata las veces necesarias y se sustituye (ella y sus derivadas) en la ED original; si se reduce a una identidad ($0=0$), es solución. Además hay que determinar el **intervalo de definición** $I$ intersectando el dominio de la función con el dominio de sus derivadas involucradas.

> Ejemplo: verificar que $y=e^{-2\sqrt{x-1}}$ es solución de $\sqrt{x-1}\,\dfrac{dy}{dx}+y=0$.
> $$\dfrac{dy}{dx}=\dfrac{-e^{-2\sqrt{x-1}}}{\sqrt{x-1}}\;\Rightarrow\; \sqrt{x-1}\left(\dfrac{-e^{-2\sqrt{x-1}}}{\sqrt{x-1}}\right)+e^{-2\sqrt{x-1}}=0 \;\Rightarrow\; 0=0\;\checkmark$$
> $\text{Dom } y=[1,\infty)$, $\text{Dom } y'=(1,\infty)$ $\Rightarrow$ $I=(1,\infty)$.

Cuando la solución es implícita, se usa **derivación implícita** (regla de la cadena tratando $y=\phi(x)$) para comprobar que se satisface la ED.

También se puede pedir la **familia de curvas** con cierta pendiente dada $m(x,y)$: se plantea $\dfrac{dy}{dx}=m(x,y)$ y se resuelve como PVI/ED según el caso (ej. rectas tangentes a una curva, o curvas con pendiente prescrita que pasan por un punto).

### 1.5 Problema de Valor Inicial (PVI) de primer orden
**Definición.** Un PVI de primer orden consiste en:
$$
\text{Resolver: } \dfrac{dy}{dx}=f(x,y) \quad \text{sujeta a } y(x_0)=y_0
$$
La solución de un PVI es una función $y=\phi(x)$ que es solución de la ED **y además** satisface la condición inicial (C.I.); esta solución es una solución particular de la ED.

**Resolver un PVI implica:**
1. Determinar la familia uniparamétrica (o $n$-paramétrica) de soluciones de la ED.
2. Usar la condición inicial para determinar el valor numérico del parámetro (o parámetros).
3. Sustituir el valor calculado para obtener la solución particular, definida en algún intervalo $I$ que contenga al punto inicial $(x_0,y_0)$.

### 1.6 Teorema de existencia y unicidad
Al considerar un PVI surgen dos preguntas: **¿existe solución?** y, si existe, **¿es única?**

**Teorema (existencia y unicidad para EDOs de 1er orden).** Sea $R$ una región rectangular en el plano $xy$ definida por $a\le x\le b$, $c\le y\le d$, que contiene al punto $(x_0,y_0)$ en su interior. Si $f(x,y)$ y $\partialdiff{f}{y}$ son continuas en $R$, entonces existe algún intervalo $I_0=(x_0-h,x_0+h)\subseteq[a,b]$, $h>0$, y una función **única** $y(x)$ definida en $I_0$ que es solución del PVI
$$\dfrac{dy}{dx}=f(x,y), \quad y(x_0)=y_0$$

> Nota: si las condiciones del teorema no se cumplen, el teorema **no concluye nada** (ni afirma ni niega existencia/unicidad) — hay que analizar el caso aparte.

**Aplicación práctica:** se calcula $f(x,y)$ y $\partialdiff{f}{y}$, se determina el dominio de cada una, y la intersección da la región $R$ donde el punto inicial garantiza existencia y unicidad. Ejemplo: para $\dfrac{dy}{dx}=xy^{1/2}$, $\partialdiff{f}{y}=\dfrac{x}{2\sqrt y}$ requiere $y>0$; el punto $(1,2)$ cae en esa región (aplica el teorema), mientras que $(1,-1)$ no (no aplica, $y<0$).

### 1.7 Campos direccionales y método de las isóclinas
Técnica gráfica para bosquejar soluciones de una ED de primer orden $y'=f(x,y)$ sin resolverla explícitamente.

- La ED en su forma normal da la **pendiente** de la función desconocida $y=\phi(x)$ en cada punto $(x,y)$.
- Evaluando $f$ sistemáticamente en una red de puntos y trazando en cada uno un segmento con esa pendiente, se obtiene el **campo direccional** (o campo de pendientes).
- $m=\tan(\theta)=f(x_0,y_0)$ en cada punto.

**Isóclina:** para una ED $y'=f(x,y)$, es el conjunto de puntos donde las curvas solución tienen **pendiente constante** $c$, es decir, la curva de nivel $f(x,y)=c$. Trazando varias isóclinas (para distintos $c$) y sus marcas de pendiente, se bosqueja el campo direccional completo y, a partir de él, curvas solución particulares.

> Ejemplo: $y'=1+x-y$. Haciendo $f(x,y)=c$: $y=x+1-c$ (familia de rectas paralelas, pendiente 1). Para cada valor de $c$ se traza la recta y sobre ella marcas con ángulo $\theta=\tan^{-1}(f)$. Bosquejando las curvas que pasan por $(2,1)$ y por $(-1,2)$, se observa que cuando $x\to\infty$, $y\to\infty$; cuando $x\to-\infty$, $y\to-\infty$; y todas las soluciones tienen como asíntota oblicua a $y=x$.

![[Ecuaciones Diferenciales U1 Campo direccional e isoclinas-20260824214554.png]]

### 1.8 Análisis cualitativo: ecuaciones diferenciales autónomas
**Definición.** Una ED de primer orden es **autónoma** si tiene la forma $y'=f(y)$, es decir, $f$ no depende explícitamente de $x$ (o $t$).

| ED autónoma | ED no autónoma |
|---|---|
| $\dfrac{dT}{dt}=k(T-T_m)$ | $\dfrac{dw}{dt}=6t-\dfrac{w}{100}$ |
| $\dot x=\tfrac34 x(x-1)$ | $y'=2t+y$ |

Como $f$ no depende de $x$, las isóclinas son rectas horizontales: las soluciones tienen la misma pendiente a lo largo de cada recta $y=$ constante.

#### Puntos de equilibrio (críticos / estacionarios)
$a\in\mathbb R$ es un **punto de equilibrio** de $y'=f(y)$ si $f(a)=0$ (raíz de $f$). Todo punto de equilibrio define una **solución de equilibrio** (o estacionaria) $y(x)=a$ (constante), que se verifica sustituyendo: $y'=0=f(a)=0\;\checkmark$.

#### Estabilidad (línea de fase)
Con los puntos de equilibrio sobre el eje $y$ y el signo de $f(y)$ entre ellos, se clasifica cada uno:

| Tipo | Comportamiento de trayectorias cercanas | Estabilidad |
|---|---|---|
| **Pozo** (sink) | Todas se acercan al punto | Estable |
| **Fuente** (source) | Todas se alejan del punto | Inestable |
| **Silla** (node) | Se acercan de un lado y se alejan del otro | Semiestable |

**Método:** se evalúa el signo de $f(y)$ en subintervalos entre puntos de equilibrio consecutivos; signo positivo $\Rightarrow$ flechas hacia arriba (creciente), signo negativo $\Rightarrow$ flechas hacia abajo (decreciente); combinando los signos en ambos lados de cada equilibrio se determina su tipo (pozo/fuente/silla).

#### Monotonía y concavidad de las soluciones
- Si $y'=f(y)>0$ $\Rightarrow$ $y=\phi(x)$ es **creciente**; si $f(y)<0$ $\Rightarrow$ **decreciente**.
- Si $y''=f'(y)\cdot f(y)>0$ $\Rightarrow$ $y=\phi(x)$ es **cóncava hacia arriba**; si $f'(y)\cdot f(y)<0$ $\Rightarrow$ **cóncava hacia abajo**.

> Ejemplo: $y'=y^3-2y^2+y=y(y-1)^2$. Puntos de equilibrio: $y=0$ (fuente/inestable), $y=1$ (silla/semiestable, pues $f(y)=y(y-1)^2\ge0$ siempre). Para $y(0)=\tfrac12$: cuando $t\to\infty$, $y\to1$. Para $y(1)=-\tfrac12$: cuando $t\to\infty$, $y\to-\infty$. Para $y(2)=2$: cuando $t\to\infty$, $y\to\infty$.

### 1.9 Ecuaciones de variables separables
**Definición.** Una ED es de **variables separables** si se puede escribir como
$$
\dfrac{dy}{dx}=f(x,y)=g(x)\cdot h(y)
$$
es decir, el lado derecho se factoriza como producto de una función solo de $x$ por una función solo de $y$. (No toda ED de primer orden se puede escribir así: p. ej. $y'=y+\sin(t)$ o $\dot x=1+tx$ **no** son de variables separables.)

**Método de solución:**
1. Si $h(y)\neq0$, dividir entre $h(y)$: $\dfrac{1}{h(y)}\dfrac{dy}{dx}=g(x)$.
2. Integrar respecto a $x$ ambos lados: $\displaystyle\int \dfrac{1}{h(y)}\,dy=\int g(x)\,dx$.
3. Obtener $P(y)-G(x)=C$ (solución general, generalmente implícita), donde $P$ y $G$ son las antiderivadas de $1/h(y)$ y $g(x)$.
4. Si hay condición inicial, sustituir para hallar $C$ y, si es posible, despejar $y$ para la forma explícita.

> Ejemplo (PVI): $\dfrac{dy}{dx}=\dfrac{x-5}{y^2}$, $y(0)=1$.
> $$y^2\,dy=(x-5)\,dx \;\Rightarrow\; \dfrac{1}{3}y^3=\dfrac{x^2}{2}-5x+C$$
> Con $y(0)=1$: $C=\tfrac13$. Solución implícita: $\tfrac13y^3-\tfrac{x^2}2+5x=\tfrac13$. Solución explícita: $y=\sqrt[3]{1+\tfrac32x^2-15x}$.

> Ejemplo (con sustitución trigonométrica): $\dfrac{dy}{dx}=1-x+y^2-xy^2=(1-x)(1+y^2)$.
> $$\dfrac{dy}{1+y^2}=(1-x)\,dx \;\Rightarrow\; \arctan(y)=x-\dfrac{x^2}{2}+C \;\Rightarrow\; y=\tan\!\left(x-\dfrac{x^2}2+C\right)$$
> Con $y(0)=1$: $C=\pi/4$.

### 1.10 Ecuaciones diferenciales lineales de primer orden
**Forma estándar:**
$$
a_1(x)\dfrac{dy}{dx}+a_0(x)y=g(x),\quad a_1(x)\neq0 \quad\Longrightarrow\quad \dfrac{dy}{dx}+P(x)y=F(x)
$$
donde $P(x)=\dfrac{a_0(x)}{a_1(x)}$ y $F(x)=\dfrac{g(x)}{a_1(x)}$.

**Idea del método (factor integrante):** se busca una función $\mu(x)$ tal que al multiplicar toda la ecuación por ella, el lado izquierdo se convierta en la derivada exacta de un producto $\dfrac{d}{dx}\big[\mu(x)\,y\big]$:
$$
\mu(x)\left(\dfrac{dy}{dx}+P(x)y\right)=\mu(x)F(x)
$$
Comparando con $\dfrac{d}{dx}(\mu y)=\mu\dfrac{dy}{dx}+y\dfrac{d\mu}{dx}$, se necesita que $\dfrac{d\mu}{dx}=\mu(x)P(x)$, una ED de variables separables que da:
$$
\boxed{\mu(x)=e^{\int P(x)\,dx}}
$$
Con el factor integrante, la ecuación se reduce a $\dfrac{d}{dx}\big[\mu(x)y\big]=\mu(x)F(x)$, y basta integrar ambos lados respecto a $x$ y despejar $y$.

> Ejemplo introductorio (caso particular con $P(x)=1/x$): $x\dfrac{dy}{dx}+y=\cos(2x)+x$, $x\neq0$. Como $\dfrac{d}{dx}(xy)=x\dfrac{dy}{dx}+y$:
> $$\dfrac{d}{dx}(xy)=\cos(2x)+x \;\Rightarrow\; xy=\dfrac12\sin(2x)+\dfrac{x^2}2+C \;\Rightarrow\; y=\dfrac{\sin(2x)}{2x}+\dfrac x2+\dfrac Cx$$

**Resumen del método (factor integrante), en 6 pasos:**
1. Llevar la ED a su forma estándar $\dfrac{dy}{dx}+P(x)y=F(x)$.
2. Encontrar el factor integrante $\mu(x)=e^{\int P(x)\,dx}$.
3. Multiplicar toda la ED por $\mu(x)$.
4. Reescribir el lado izquierdo como la derivada de un producto: $\dfrac{d}{dx}\big(\mu(x)y\big)=\mu(x)F(x)$.
5. Integrar respecto a $x$ ambos lados.
6. Despejar $y$.

> Nota: si la ecuación es lineal en $x$ en función de $y$ (es decir, $\dfrac{dx}{dy}+P(y)x=F(y)$), el mismo método aplica intercambiando los papeles de $x$ y $y$, con $\mu(y)=e^{\int P(y)\,dy}$.

### 1.11 Aplicaciones de las ecuaciones de primer orden

#### a) Ley de enfriamiento/calentamiento de Newton
La tasa de cambio de la temperatura de un cuerpo es directamente proporcional a la diferencia entre la temperatura del cuerpo $T(t)$ y la del medio que lo rodea $T_m$ (constante):
$$
\dfrac{dT}{dt}=k(T-T_m), \qquad k<0 \text{ (el cuerpo tiende a la temperatura del medio)}
$$
Es una ED ordinaria, de primer orden, lineal, no homogénea, de variables separables y **autónoma**. Su único punto de equilibrio es $T=T_m$ (pozo, estable, ya que $k<0$): toda solución tiende asintóticamente a $T_m$ cuando $t\to\infty$, independientemente de la temperatura inicial.

Resolviendo por separación de variables: $\ln|T-T_m|=kt+C \;\Rightarrow\; T(t)=T_m+Ae^{kt}$, donde $A=T(0)-T_m$.

> Ejemplo: un termómetro marca $100°F$ y se coloca en un medio a $70°F$ constantes. Después de 6 min marca $80°F$. Se obtiene $T(t)=70+30\cdot3^{-t/6}$ (equivalentemente $70+30\,e^{-\frac{\ln3}{6}t}$). Con esto: $T(20)\approx70.77°F$; despejando $t$ para $T=90°F$ da $t\approx2.21$ min.

> Ejemplo clásico (aplicación forense): un cuerpo se encuentra a $37.5°C$ al mediodía en un cuarto a $16°C$; una hora después marca $33.7°C$. Modelando $T(t)=16+21e^{kt}$ y usando las dos lecturas para hallar $k$ y el desfase de tiempo, se estima la **hora de la muerte** $\approx$ 9:08 a. m. (considerando temperatura corporal normal de $37°C$).

#### b) Circuitos eléctricos RC y RL (serie, con fuente)
Se analizan aplicando la **Ley de voltaje de Kirchhoff (LVK)**: *"En una malla o lazo cerrado, la suma de las elevaciones de potencial es igual a la suma de las caídas de potencial"* (equivalentemente, la suma algebraica de los voltajes en un lazo cerrado es cero). Se usa $i(t)=\dfrac{dq}{dt}$, con $q(t)$ la carga (Coulombs) e $i(t)$ la corriente (Amperes).

**Circuito RC** (resistor + capacitor en serie con fuente $E(t)$): partiendo de $V_S+V_R+V_C=0$ con $V_R=iR$, $V_C=\dfrac1C q$:
$$
R\dfrac{dq}{dt}+\dfrac1C q=E(t)
$$
ED lineal de primer orden en $q(t)$; se resuelve con factor integrante $\mu(t)=e^{t/RC}$.

> Ejemplo (fase de descarga): $R\dfrac{dq}{dt}+\dfrac1C q=0$, con $q(0)=28\,\mu C$, $R=1\text k\Omega$, $C=5\,\mu F$. Solución: $q(t)=28\,\mu C\cdot e^{-200t}$. Se puede despejar el tiempo para llegar a una carga objetivo (p. ej. $q=0.1\,\mu C \Rightarrow t\approx16$ ms), o evaluar $V_C(t)=q(t)/C$ para un voltaje objetivo.

**Circuito RL** (resistor + inductor en serie con fuente): partiendo de $L\dfrac{di}{dt}+Ri=V_R\;\Rightarrow$
$$
\dfrac{di}{dt}+\dfrac RL i=\dfrac{E(t)}{L}
$$
ED lineal de primer orden en $i(t)$.

> Ejemplo: $R=1\text k\Omega$, $L=2\text H$, $E(t)=60\text V$, $i(0)=0\text A$. Se obtiene $i(t)=\dfrac{3}{25}-\dfrac{3}{25}e^{-500t}$ (A). De aquí: corriente de estado estable cuando $t\to\infty$: $i\to\dfrac3{25}=0.12$ A; tiempo para alcanzar $i=50\text{mA}$: $t\approx1.08$ ms; $i(6\text{ms})\approx114$ mA.

#### c) Caída libre con resistencia del aire (mecánica)
Segunda ley de Newton, $\sum F=ma$, con $a=\ddot y=\dfrac{dv}{dt}$.

- **Sin resistencia del aire:** $m\ddot y=mg \Rightarrow \ddot y=g$, de donde $v(t)=gt+C$ y $y(t)=\tfrac12gt^2+ct+d$ (caída libre clásica).
- **Con resistencia del aire** (fuerza de fricción $F_2=kv$ proporcional a la velocidad, opuesta al movimiento): $\sum F=mg-kv$, entonces
$$
m\dfrac{dv}{dt}=mg-kv \quad\Longrightarrow\quad \dfrac{dv}{dt}+\dfrac km v=g
$$
ED lineal de primer orden (y autónoma en $v$). El punto de equilibrio es la **velocidad terminal** $v=\dfrac{mg}{k}$, que resulta un pozo estable (asintóticamente estable, atractor): toda solución $v(t)\to \dfrac{mg}{k}$ cuando $t\to\infty$, sin importar la velocidad inicial.

> Ejemplo (problema del paracaidista, con cambio de $k$ al abrir el paracaídas): se plantea $\dfrac{dv}{dt}+\dfrac km v=g$ en dos tramos (antes y después de abrir el paracaídas, cada uno con su propia $k$), se resuelve cada tramo por separado con la condición inicial dada por el valor final del tramo anterior (empalme de soluciones), y se integra $v(t)$ para obtener la posición $s(t)$.

---

## Unidad: Ecuaciones diferenciales lineales de orden superior

### 2.1 PVI y teorema de existencia y unicidad (orden $n$)
Para una ED lineal de orden $n$: $a_n(x)y^{(n)}+a_{n-1}(x)y^{(n-1)}+\cdots+a_1(x)y'+a_0(x)y=g(x)$, el PVI asociado agrega $n$ condiciones iniciales: $y(x_0)=y_0,\ y'(x_0)=y_1,\ \dots,\ y^{(n-1)}(x_0)=y_{n-1}$.

**Teorema (existencia y unicidad, caso lineal).** Si $a_n(x),\dots,a_0(x)$ y $g(x)$ son continuas en un intervalo $I$, con $a_n(x)\neq0\;\forall x\in I$, y $x_0\in I$, entonces el PVI tiene **solución única** en $I$. (A diferencia del caso no lineal, aquí no se requiere condición sobre derivadas parciales de $f$: basta continuidad de los coeficientes y que $a_n$ no se anule.)

### 2.2 Ecuaciones lineales homogéneas: teoría general
Para la ED lineal homogénea de orden $n$: $a_n(x)y^{(n)}+\cdots+a_1(x)y'+a_0(x)y=0$.

**Principio de superposición (homogéneas).** Si $y_1,y_2,\dots,y_k$ son soluciones de la ED homogénea en $I$, entonces la combinación lineal $y=c_1y_1+c_2y_2+\cdots+c_ky_k$ también es solución en $I$.

**Dependencia/independencia lineal.** Un conjunto de funciones $\{f_1,\dots,f_n\}$ es linealmente independiente en $I$ si la única solución de $c_1f_1+\cdots+c_nf_n=0\;\forall x\in I$ es $c_1=\cdots=c_n=0$; si existe una solución no trivial, son linealmente dependientes.

**Wronskiano.** Para $n$ funciones con al menos $n-1$ derivadas:
$$
W(f_1,\dots,f_n)=\begin{vmatrix} f_1 & f_2 & \cdots & f_n \\ f_1' & f_2' & \cdots & f_n' \\ \vdots & & & \vdots \\ f_1^{(n-1)} & f_2^{(n-1)} & \cdots & f_n^{(n-1)} \end{vmatrix}
$$
Si $y_1,\dots,y_n$ son soluciones de la ED lineal homogénea de orden $n$ en $I$, el conjunto es linealmente independiente en $I$ **si y solo si** $W(y_1,\dots,y_n)\neq0$ para algún (equivalentemente, para todo) $x\in I$.

**Conjunto fundamental de soluciones / solución general.** Un conjunto $\{y_1,\dots,y_n\}$ de soluciones l.i. de la ED homogénea de orden $n$ en $I$ es un **conjunto fundamental**; la solución general (homogénea) es $y_c=c_1y_1+\cdots+c_ny_n$.

### 2.3 Reducción de orden
Método para obtener una segunda solución $y_2$, linealmente independiente, a partir de una solución conocida $y_1$ de una ED lineal homogénea de 2do orden $y''+P(x)y'+Q(x)y=0$. Se propone $y_2=u(x)\,y_1(x)$, se sustituye en la ED, y se reduce a una ED de primer orden en $u'$. El resultado general (fórmula de Abel) es:
$$
\boxed{y_2=y_1(x)\displaystyle\int \dfrac{e^{-\int P(x)\,dx}}{[y_1(x)]^2}\,dx}
$$

### 2.4 Ecuaciones lineales homogéneas con coeficientes constantes
$$
a_ny^{(n)}+a_{n-1}y^{(n-1)}+\cdots+a_1y'+a_0y=0,\quad a_i\in\mathbb R
$$
**Idea:** proponer $y=e^{mx}$ como solución candidata. Al sustituir y factorizar $e^{mx}$ (nunca cero), se obtiene la **ecuación característica** (o ecuación auxiliar):
$$
a_nm^n+a_{n-1}m^{n-1}+\cdots+a_1m+a_0=0
$$
Se resuelve para las $n$ raíces $m_1,\dots,m_n$ y se arma la solución general según el tipo de cada raíz.

**Caso 2do orden $ay''+by'+cy=0$**, ecuación característica $am^2+bm+c=0$:

| Caso (discriminante) | Raíces | Solución general |
|---|---|---|
| Reales y distintas ($b^2-4ac>0$) | $m_1\neq m_2$ | $y=c_1e^{m_1x}+c_2e^{m_2x}$ |
| Reales e iguales ($b^2-4ac=0$) | $m_1=m_2=m$ | $y=c_1e^{mx}+c_2xe^{mx}$ (la segunda solución sale por reducción de orden) |
| Complejas conjugadas ($b^2-4ac<0$) | $m=\alpha\pm i\beta$ | $y=e^{\alpha x}\big(c_1\cos(\beta x)+c_2\sin(\beta x)\big)$ (vía fórmula de Euler $e^{i\theta}=\cos\theta+i\sin\theta$) |

**Orden superior:** se generaliza raíz por raíz:
- Raíz real simple $m$: aporta $c\,e^{mx}$.
- Raíz real de multiplicidad $k$: aporta $(c_1+c_2x+\cdots+c_kx^{k-1})e^{mx}$.
- Par complejo simple $\alpha\pm i\beta$: aporta $e^{\alpha x}(c_1\cos\beta x+c_2\sin\beta x)$.
- Par complejo de multiplicidad $k$: aporta $e^{\alpha x}\big[(c_1+c_2x+\cdots+c_kx^{k-1})\cos\beta x+(d_1+d_2x+\cdots+d_kx^{k-1})\sin\beta x\big]$.

### 2.5 Ecuaciones lineales no homogéneas: teoría general
$$
a_ny^{(n)}+\cdots+a_1y'+a_0y=g(x),\quad g(x)\not\equiv0
$$
**Solución general** $y=y_c+y_p$, donde:
- $y_c$ (función complementaria) es la solución general de la ED homogénea asociada.
- $y_p$ es **cualquier** solución particular de la ED no homogénea.

Dos métodos para hallar $y_p$: **coeficientes indeterminados** (cuando $g(x)$ tiene forma "simple": polinomios, exponenciales, senos/cosenos, o combinaciones/productos de estos — y los coeficientes de la ED son constantes) y **variación de parámetros** (método general, aplica siempre).

#### Método de coeficientes indeterminados — idea
Se propone una $y_p$ con la misma forma "familiar" que $g(x)$ (con coeficientes literales por determinar), incluyendo todos los términos que generan sus derivadas sucesivas. Se sustituye en la ED no homogénea y se igualan coeficientes para resolver las incógnitas. **No es aplicable** si $g(x)$ contiene $\ln x$, $1/x$, $\tan x$, $\arcsin x$, etc.

**Tabla de formas de $y_p$ según $g(x)$:**

| $g(x)$ | Forma propuesta de $y_p$ |
|---|---|
| $1$ (constante) | $A$ |
| $5x+7$ | $Ax+B$ |
| $3x^2-2$ | $Ax^2+Bx+C$ |
| $x^3-x+1$ | $Ax^3+Bx^2+Cx+D$ |
| $\sin(4x)$ o $\cos(4x)$ | $A\cos(4x)+B\sin(4x)$ |
| $e^{5x}$ | $Ae^{5x}$ |
| $(9x-2)e^{5x}$ | $(Ax+B)e^{5x}$ |
| $x^2e^{5x}$ | $(Ax^2+Bx+C)e^{5x}$ |
| $e^{5x}\sin(4x)$ | $Ae^{5x}\cos(4x)+Be^{5x}\sin(4x)$ |
| $x^2\sin(4x)$ | $(Ax^2+Bx+C)\cos(4x)+(Dx^2+Ex+F)\sin(4x)$ |
| $xe^{3x}\cos(4x)$ | $(Ax+B)e^{3x}\cos(4x)+(Cx+D)e^{3x}\sin(4x)$ |

**Regla de multiplicación (duplicidad).** Si algún término propuesto en $y_p$ ya es solución de la ED homogénea asociada (aparece en $y_c$), se debe multiplicar esa parte de $y_p$ por $x^n$, donde $n$ es el entero positivo más pequeño que elimina la duplicación.

> Ejemplo de duplicidad: para $y''-4y'+4y=g(x)$ con $y_c=c_1e^{2x}+c_2xe^{2x}$ y $g(x)=x^2e^{2x}$, la forma "natural" $y_p=(Ax^2+Bx+C)e^{2x}$ duplica términos de $y_c$; se multiplica por $x^2$: $y_p=(Ax^4+Bx^3+Cx^2)e^{2x}$.

### 2.6 Variación de parámetros
Método general (aplica aunque $g(x)$ no tenga forma "simple" o los coeficientes no sean constantes). Para $y''+P(x)y'+Q(x)y=g(x)$ con $y_c=c_1y_1+c_2y_2$ conocida, se propone
$$
y_p=u_1(x)y_1(x)+u_2(x)y_2(x)
$$
Imponiendo una condición auxiliar ($u_1'y_1+u_2'y_2=0$) para simplificar, se llega a un sistema lineal en $u_1',u_2'$ cuya solución (por Cramer, usando el Wronskiano) es:
$$
u_1'=\dfrac{W_1}{W}=\dfrac{-y_2\,g(x)}{W(y_1,y_2)}, \qquad u_2'=\dfrac{W_2}{W}=\dfrac{y_1\,g(x)}{W(y_1,y_2)}
$$
donde $W_1=\begin{vmatrix}0 & y_2\\ g(x) & y_2'\end{vmatrix}$, $W_2=\begin{vmatrix}y_1 & 0\\ y_1' & g(x)\end{vmatrix}$.

**Resumen del método, en 6 pasos:**
1. Resolver la ED homogénea asociada para obtener $y_c=c_1y_1+c_2y_2$.
2. Calcular el Wronskiano $W(y_1,y_2)$.
3. Calcular $W_1$ y $W_2$ (sustituyendo la columna correspondiente por $[0,\,g(x)]^T$).
4. Integrar $u_1=\displaystyle\int\dfrac{W_1}{W}dx$, $u_2=\displaystyle\int\dfrac{W_2}{W}dx$.
5. Formar $y_p=u_1y_1+u_2y_2$.
6. La solución general es $y=y_c+y_p$.

---

## Unidad: Aplicaciones de EDs de 2do orden — sistemas masa-resorte y circuitos RLC

### 3.1 Movimiento vibratorio en sistemas mecánicos simples (masa-resorte)

**Sin amortiguamiento (Movimiento Armónico Simple).** Por la 2da ley de Newton, con la fuerza restauradora del resorte $F=-kx$ (Ley de Hooke, $k$ = constante del resorte) medida desde la posición de equilibrio:
$$
m\dfrac{d^2x}{dt^2}+kx=0 \quad\Longrightarrow\quad \dfrac{d^2x}{dt^2}+\omega^2x=0, \qquad \omega^2=\dfrac km
$$
sujeta a $x(0)=x_0$ (posición inicial), $x'(0)=v_0$ (velocidad inicial). Solución: $x(t)=c_1\cos(\omega t)+c_2\sin(\omega t)=A\sin(\omega t+\phi)$, donde:

| Símbolo | Significado | Fórmula |
|---|---|---|
| $A$ | Amplitud | $A=\sqrt{c_1^2+c_2^2}$ |
| $\phi$ | Ángulo de fase / desfasamiento | $\phi=\tan^{-1}(c_1/c_2)+\theta$ (según cuadrante) |
| $\omega$ | Frecuencia angular | $\omega=\sqrt{k/m}$ (rad/s) |
| $f$ | Frecuencia (lineal) | $f=\omega/2\pi$ (Hz) |
| $T$ | Periodo | $T=1/f=2\pi/\omega$ (s) |

**Con amortiguamiento.** Se agrega una fuerza de amortiguamiento proporcional a la velocidad, $F_A=-\beta\dfrac{dx}{dt}$ ($\beta$ = constante de amortiguamiento):
$$
m\dfrac{d^2x}{dt^2}+\beta\dfrac{dx}{dt}+kx=0 \;\Longrightarrow\; \dfrac{d^2x}{dt^2}+2\lambda\dfrac{dx}{dt}+\omega^2x=0,\quad 2\lambda=\dfrac\beta m,\;\omega^2=\dfrac km
$$
Ecuación característica $m^2+2\lambda m+\omega^2=0$, con $m_{1,2}=-\lambda\pm\sqrt{\lambda^2-\omega^2}$. Tres casos según el signo de $\lambda^2-\omega^2$:

| Caso | Condición | Raíces | $x_c(t)$ | Comportamiento |
|---|---|---|---|---|
| **I. Sobreamortiguado** | $\lambda^2-\omega^2>0$ | Reales distintas | $c_1e^{m_1t}+c_2e^{m_2t}$ | Decae sin oscilar (regresa al equilibrio lentamente, sin cruzarlo) |
| **II. Críticamente amortiguado** | $\lambda^2-\omega^2=0$ | Reales iguales | $e^{-\lambda t}(c_1+c_2t)$ | Decae sin oscilar, en el menor tiempo posible sin oscilación |
| **III. Subamortiguado** | $\lambda^2-\omega^2<0$ | Complejas $-\lambda\pm i\sqrt{\omega^2-\lambda^2}$ | $e^{-\lambda t}\big(c_1\cos(\sqrt{\omega^2-\lambda^2}\,t)+c_2\sin(\sqrt{\omega^2-\lambda^2}\,t)\big)$ | Oscila con amplitud decreciente (envolvente exponencial) |

![[Ecuaciones Diferenciales U3 Casos de amortiguamiento masa-resorte-20260824214042.png]]

**Con fuerza externa (respuesta forzada).** Si se aplica una fuerza externa $f(t)$: $m\dfrac{d^2x}{dt^2}+\beta\dfrac{dx}{dt}+kx=f(t)$; la solución es $x(t)=x_c(t)+x_p(t)$ (transitoria + estacionaria).
- **Sin amortiguamiento, con $f(t)=F_0\cos(\gamma t)$:** si $\gamma\neq\omega_0$ (frecuencia natural), $x_p(t)=A\cos(\gamma t)+B\sin(\gamma t)$; si $\gamma=\omega_0$, ocurre **resonancia pura**: la amplitud de la respuesta crece sin cota con el tiempo ($x_p(t)=At\cos(\omega_0t)+Bt\sin(\omega_0t)$), fenómeno importante en el diseño de sistemas mecánicos (evitar excitar la frecuencia natural).

> Ejemplo (críticamente amortiguado): una masa que pesa 8 lb estira un resorte 2 pies ($k=F/s=8/2=4\;\text{lb/ft}$, $m=W/g=8/32=\tfrac14$ slug), con una fuerza de amortiguamiento igual a 2 veces la velocidad instantánea ($\beta=2$), liberada desde la posición de equilibrio ($x(0)=0$) con velocidad ascendente de 3 ft/s ($x'(0)=-3$). Modelo: $\tfrac14\ddot x+2\dot x+4x=0\;\Rightarrow\;\ddot x+8\dot x+16x=0$. Ecuación característica $m^2+8m+16=(m+4)^2=0$: raíz doble $m=-4$ (críticamente amortiguado). Aplicando las C.I. a $x(t)=e^{-4t}(C_1+C_2t)$ se obtiene $C_1=0$, $C_2=-3$, así:
> $$x(t)=-3t\,e^{-4t}$$
> (la masa se aleja del equilibrio, alcanza un desplazamiento máximo y regresa asintóticamente a $x=0$ **sin oscilar** — curva de un solo "lóbulo", característica de este caso).

### 3.2 Circuito RLC en serie (analogía eléctrica-mecánica)
Con resistor, inductor y capacitor en serie con fuente $E(t)$, aplicando LVK: $L\dfrac{d^2q}{dt^2}+R\dfrac{dq}{dt}+\dfrac1Cq=E(t)$, o en forma normalizada:
$$
\dfrac{d^2q}{dt^2}+\dfrac RL\dfrac{dq}{dt}+\dfrac1{LC}q=\dfrac{E(t)}{L}
$$
Es la **misma estructura matemática** que el sistema masa-resorte-amortiguador, con la analogía:

| Mecánico | $m$ | $\beta$ | $k$ | $x(t)$ | $f(t)$ |
|---|---|---|---|---|---|
| Eléctrico | $L$ | $R$ | $1/C$ | $q(t)$ | $E(t)$ |

Por lo tanto aplican los mismos 3 casos (usando $2\lambda=R/L$, $\omega^2=1/(LC)$): **sobreamortiguado** ($\lambda^2-\omega^2>0$), **críticamente amortiguado** ($\lambda^2-\omega^2=0$) y **subamortiguado** ($\lambda^2-\omega^2<0$, circuito oscilatorio con amplitud decreciente).

---

## Unidad: Transformada de Laplace

### 4.1 Definición
Sea $f$ una función definida para $t\geq0$. La **transformada de Laplace** de $f$ se define como
$$
\mathcal L\{f(t)\}=\int_0^\infty e^{-st}f(t)\,dt = F(s)
$$
siempre que la integral (impropia) converja. Cuando converge, el resultado es una función de $s$ (variable compleja, $s=\sigma+j\omega$, aunque en la práctica del curso se trabaja como variable real). **Notación:** función minúscula para el original, mayúscula para su transformada: $\mathcal L\{f(t)\}=F(s)$, $\mathcal L\{y(t)\}=Y(s)$, $\mathcal L\{q(t)\}=Q(s)$, etc.

**Función de orden exponencial.** $f(t)$ es de orden exponencial $c$ si existen constantes $M,c>0$ y $T>0$ tales que $|f(t)|\leq Me^{ct}$ para toda $t>T$ (su gráfica no crece más rápido que $Me^{ct}$). Nota: $f(t)=e^{t^2}$ **no** es de orden exponencial.

**Condiciones suficientes de existencia de $\mathcal L\{f(t)\}$:** si $f(t)$ es (a) continua por tramos en $[0,\infty)$ y (b) de orden exponencial $c$ para $t>T$, entonces $\mathcal L\{f(t)\}$ existe para $s>c$.

**Linealidad.** $\mathcal L$ es un operador (transformación) lineal: $\mathcal L\{af(t)+bg(t)\}=aF(s)+bG(s)$.

### 4.2 Tabla de transformadas elementales

| $f(t)$ | $F(s)=\mathcal L\{f(t)\}$ |
|---|---|
| $1$ | $\dfrac1s$ |
| $t^n,\;n=1,2,3,\dots$ | $\dfrac{n!}{s^{n+1}}$ |
| $e^{at}$ | $\dfrac1{s-a}$ |
| $\sin(kt)$ | $\dfrac{k}{s^2+k^2}$ |
| $\cos(kt)$ | $\dfrac{s}{s^2+k^2}$ |
| $\sinh(kt)$ | $\dfrac{k}{s^2-k^2}$ |
| $\cosh(kt)$ | $\dfrac{s}{s^2-k^2}$ |

> Ejemplos calculados directo de la definición (integrando $\int_0^\infty e^{-st}f(t)\,dt$, típicamente por partes): $\mathcal L\{1\}=1/s$, $\mathcal L\{t\}=1/s^2$, $\mathcal L\{e^{-3t}\}=1/(s+3)$, $\mathcal L\{\sin(2t)\}=2/(s^2+4)$.

### 4.3 Transformada inversa
Si $F(s)=\mathcal L\{f(t)\}$, entonces $f(t)$ es la **transformada inversa** de $F(s)$: $f(t)=\mathcal L^{-1}\{F(s)\}$. $\mathcal L^{-1}$ también es lineal: $\mathcal L^{-1}\{aF(s)+bG(s)\}=a\mathcal L^{-1}\{F(s)\}+b\mathcal L^{-1}\{G(s)\}$. Se usa la tabla de transformadas "en reversa", manipulando algebraicamente $F(s)$ (completar cuadrado, separar en fracciones, ajustar constantes) para llevarla a una forma reconocible.

### 4.4 Teoremas de traslación

**Primer teorema de traslación (traslación en el eje $s$).** Si $\mathcal L\{f(t)\}=F(s)$ y $a\in\mathbb R$, entonces
$$
\mathcal L\{e^{at}f(t)\}=F(s-a)
$$
(multiplicar por $e^{at}$ en $t$ desplaza la transformada en $s$, sin esfuerzo adicional). Forma para la inversa: $\mathcal L^{-1}\{F(s-a)\}=e^{at}f(t)$.

**Función escalón unitario (de Heaviside).** $\displaystyle u(t-a)=\begin{cases}0 & 0\leq t<a\\ 1 & t\geq a\end{cases}$. Permite escribir de forma compacta funciones definidas por tramos o "activadas/desactivadas" en cierto tiempo — típico de fuerzas externas o voltajes aplicados que se encienden/apagan. Ejemplo: una función escalonada $f(t)=2,\,0\le t<2;\ -1,\,2\le t<3;\ 0,\,t\geq3$ se escribe $f(t)=2u(t)-3u(t-2)+u(t-3)$.

**Segundo teorema de traslación (traslación en el eje $t$).** Si $F(s)=\mathcal L\{f(t)\}$ y $a>0$:
$$
\mathcal L\{f(t-a)\,u(t-a)\}=e^{-as}F(s)
$$
Forma alterna (para funciones no dadas ya en términos de $t-a$): $\mathcal L\{g(t)\,u(t-a)\}=e^{-as}\mathcal L\{g(t+a)\}$.

**Derivada de una transformada (multiplicación por $t^n$).** $\dfrac{d}{ds}F(s)=\mathcal L\{-t\,f(t)\}$, y en general $\mathcal L\{t^nf(t)\}=(-1)^n\dfrac{d^n}{ds^n}F(s)$.

### 4.5 Transformada de una derivada (clave para resolver PVI)
Si $f,f',f'',\dots,f^{(n-1)}$ son continuas en $[0,\infty)$ y de orden exponencial, y $f^{(n)}$ es continua por tramos en $[0,\infty)$:
$$
\mathcal L\{f^{(n)}(t)\}=s^nF(s)-s^{n-1}f(0)-s^{n-2}f'(0)-\cdots-f^{(n-1)}(0)
$$
Casos usados en la práctica ($n=1,2$):
$$
\mathcal L\{y'\}=sY(s)-y(0), \qquad \mathcal L\{y''\}=s^2Y(s)-sy(0)-y'(0)
$$
Esta propiedad es la que permite convertir una ED (con condiciones iniciales) en una ecuación **algebraica** en $Y(s)$.

### 4.6 Transformada de una integral
$$
\mathcal L\left\{\int_0^t f(\tau)\,d\tau\right\}=\dfrac1s F(s)
$$

### 4.7 Convolución
Si $f$ y $g$ son continuas por tramos en $[0,\infty)$, su **convolución** es
$$
(f*g)(t)=\int_0^t f(\tau)\,g(t-\tau)\,d\tau
$$
La convolución es **conmutativa**: $f*g=g*f$.

**Teorema de convolución.** Si $f(t)$ y $g(t)$ son continuas por tramos en $[0,\infty)$ y de orden exponencial, entonces
$$
\mathcal L\{f(t)*g(t)\}=F(s)\,G(s)
$$
y, en su forma inversa (útil para invertir productos de transformadas sin fracciones parciales):
$$
\mathcal L^{-1}\{F(s)G(s)\}=f(t)*g(t)
$$

### 4.8 Solución de un PVI usando la Transformada de Laplace
La transformada de Laplace es ideal para resolver **ED lineales con coeficientes constantes sujetas a condiciones iniciales**, porque convierte la ED (que combina linealmente $y,y',y'',\dots$) en una ecuación algebraica.

**Método (para $a_ny^{(n)}+\cdots+a_1y'+a_0y=g(t)$, con $y(0)=y_0,\dots,y^{(n-1)}(0)=y_{n-1}$ dados):**
1. Aplicar $\mathcal L\{\cdot\}$ a ambos lados de la ED completa.
2. Usar la fórmula de la transformada de la derivada (§4.5) para expandir cada $\mathcal L\{y^{(k)}\}$, sustituyendo directamente las condiciones iniciales.
3. Despejar algebraicamente $Y(s)$ (queda como cociente de polinomios en $s$).
4. Descomponer $Y(s)$ en **fracciones parciales** (u otra manipulación reconocible en la tabla).
5. Aplicar $\mathcal L^{-1}\{\cdot\}$ término a término para obtener $y(t)$.

> Ejemplo: $y'+3y=g(t)$, $y(0)=6$. Aplicando Laplace: $sY(s)-6+3Y(s)=G(s)$, así $Y(s)=\dfrac{G(s)+6}{s+3}$. Con $G(s)$ del tipo $\dfrac{k}{s^2+4}$ (transformada de un seno de frecuencia 2), $Y(s)$ se descompone en fracciones parciales de la forma $\dfrac{As+B}{s^2+4}+\dfrac{C}{s+3}$, y al invertir término a término se obtiene una solución de la forma
> $$y(t)=c_1\cos(2t)+c_2\sin(2t)+c_3e^{-3t}$$
> (combinación de la respuesta natural $e^{-3t}$ del sistema con la respuesta forzada senoidal).

> Ejemplo (aplicación a circuito RLC): un inductor $L$, un capacitor $C$ y un resistor $R$ en serie con fuente $E(t)$, con $q(0)=0$, $i(0)=q'(0)=0$. Sustituyendo en $Lq''+Rq'+\tfrac1Cq=E(t)$ y aplicando Laplace (con condiciones iniciales nulas, se anulan los términos $sq(0)$ y $q'(0)$):
> $$L\big(s^2Q(s)\big)+R\big(sQ(s)\big)+\dfrac1CQ(s)=\mathcal L\{E(t)\} \;\Rightarrow\; Q(s)=\dfrac{\mathcal L\{E(t)\}}{Ls^2+Rs+1/C}$$
> Factorizando el denominador (que da las mismas raíces $-\lambda\pm\sqrt{\lambda^2-\omega^2}$ del análisis de §3.2) y aplicando fracciones parciales, se invierte término a término para obtener $q(t)$ y, derivando, $i(t)=q'(t)$.

**Problemas de práctica (de la tarea de transformadas de Laplace):**

*Usando el primer teorema de traslación / derivada de una transformada:*
- $\mathcal L\{te^{4t}\}=\dfrac{1}{(s-4)^2}$
- $\mathcal L\{e^{-t}\sin(t)\}=\dfrac{1}{s^2+2s+2}$
- $\mathcal L\{t\cos(t)\}=\dfrac{s^2-1}{(s^2+1)^2}$

*Resolviendo PVI con Laplace (usando la tabla y, cuando aplica, el segundo teorema de traslación):*
- $y''+9y=\cos(3t)$, $y(0)=2$, $y'(0)=5$. **Sol:** $y=2\cos(3t)+\dfrac53\sin(3t)+\dfrac16 t\sin(3t)$ (nótese el término $t\sin(3t)$: es **resonancia**, porque la frecuencia de la fuerza externa coincide con la frecuencia natural del sistema).
- $y''+16y=f(t)$, $y(0)=0$, $y'(0)=1$, con $f(t)=\cos(4t)$ para $0\le t<\pi$ y $f(t)=0$ para $t\geq\pi$ (fuerza que se "apaga" en $t=\pi$, se modela con $u(t-\pi)$). **Sol:** $y=\dfrac14\sin(4t)+\dfrac18t\sin(4t)+\dfrac18(t-\pi)\sin\!\big(4(t-\pi)\big)u(t-\pi)$.

---

## Notas de examen / puntos clave

- **Clasificar antes de resolver.** Orden, tipo (EDO/EDP) y linealidad determinan qué técnica aplica; en una ED lineal los coeficientes dependen **solo** de la variable independiente y $y,y',\dots$ aparecen con exponente 1, sin productos entre ellas ni dentro de funciones trascendentes.
- **Teorema de existencia y unicidad:** para EDs no lineales de 1er orden se necesita que $f(x,y)$ **y** $\partialdiff{f}{y}$ sean continuas en una región que contenga al punto inicial; para EDs **lineales** de cualquier orden basta que los coeficientes y $g(x)$ sean continuos y $a_n(x)\neq0$ (no se involucran derivadas parciales).
- **Puntos de equilibrio de una ED autónoma** $y'=f(y)$: son las raíces de $f$; su estabilidad (pozo/fuente/silla) se lee del signo de $f(y)$ a ambos lados, no hace falta resolver la ED explícitamente.
- **Separables vs. lineales de 1er orden:** si el lado derecho factoriza como $g(x)h(y)$, separar variables e integrar; si no factoriza pero es lineal en $y$, usar factor integrante $\mu(x)=e^{\int P(x)dx}$. Ambas ideas conviven en las aplicaciones clásicas (Newton, RC/RL, caída con resistencia del aire) porque casi todas esas EDs son, a la vez, lineales **y** autónomas.
- **Ecuación característica (coef. constantes):** raíces reales distintas → exponenciales separadas; raíz repetida → se multiplica por $x$ (no por $e^{mx}$ otra vez); raíces complejas $\alpha\pm i\beta$ → $e^{\alpha x}(\cos\beta x,\sin\beta x)$, nunca exponenciales complejas explícitas.
- **Coeficientes indeterminados vs. variación de parámetros:** el primero solo sirve si $g(x)$ es polinomio/exponencial/seno-coseno (o combinación) **y** los coeficientes de la ED son constantes; si $g(x)$ es $\tan x$, $\sec x$, $\ln x$, $1/x$, etc., o los coeficientes no son constantes, usar variación de parámetros. Revisar siempre duplicidad con $y_c$ antes de resolver el sistema de coeficientes.
- **Masa-resorte y RLC son la misma ecuación** ($m\leftrightarrow L$, $\beta\leftrightarrow R$, $k\leftrightarrow 1/C$, $x\leftrightarrow q$): los mismos 3 casos (sobre/crítico/subamortiguado) aplican a ambos; la resonancia (forzamiento a la frecuencia natural) hace crecer la amplitud sin cota — se reconoce en Laplace por un factor cuadrático repetido en el denominador, que al invertir produce un término $t\sin(\omega t)$ o $t\cos(\omega t)$.
- **Transformada de Laplace = atajo algebraico para PVI:** convierte derivadas en potencias de $s$ e incorpora automáticamente las condiciones iniciales (vía $\mathcal L\{y^{(n)}\}$); el trabajo se reduce a álgebra (fracciones parciales) en vez de resolver la ED directamente. La función escalón $u(t-a)$ y el segundo teorema de traslación son la herramienta para fuerzas o voltajes que se activan/desactivan en cierto tiempo.
- **Convolución** es útil para invertir un producto $F(s)G(s)$ sin descomponer en fracciones parciales, especialmente cuando $F$ o $G$ no tienen una forma "de tabla" simple.
