# Álgebra Matricial

Resumen de: *Matrices especiales y operaciones · Sistemas de ecuaciones lineales · Matriz inversa y determinantes · Dependencia/independencia lineal, base y dimensión · Transformaciones lineales · Valores y vectores característicos*

---

## Unidad 1-2: Matrices y operaciones

### Matrices especiales

- **Matriz cuadrada**: si $A$ es una matriz $m\times n$ con $m=n$, entonces $A$ se llama matriz cuadrada.
- **Matriz diagonal**: matriz cuadrada cuyos elementos pueden ser diferentes de cero sólo en su diagonal principal.

$$A = \begin{bmatrix} a_{11} & 0 & \cdots & 0 \\ 0 & a_{22} & \cdots & 0 \\ \vdots & \vdots & \ddots & \vdots \\ 0 & 0 & \cdots & a_{nn} \end{bmatrix}$$

- **Triangular superior**: matriz cuadrada con 0 como elementos en las posiciones debajo de su diagonal principal.

$$A = \begin{bmatrix} a_{11} & a_{12} & \cdots & a_{1n} \\ 0 & a_{22} & \cdots & a_{2n} \\ \vdots & \vdots & \ddots & \vdots \\ 0 & 0 & \cdots & a_{nn} \end{bmatrix}$$

- **Triangular inferior**: matriz cuadrada con 0 como elementos en las posiciones encima de su diagonal principal.

$$A = \begin{bmatrix} a_{11} & 0 & \cdots & 0 \\ a_{21} & a_{22} & \cdots & 0 \\ \vdots & \vdots & \ddots & \vdots \\ a_{m1} & a_{m2} & \cdots & a_{nn} \end{bmatrix}$$

- **Matriz identidad** $I_n$: matriz cuadrada de $n\times n$ cuyos elementos de la diagonal principal son iguales a 1 y todos los demás son cero.

$$I_n = (b_{ij}) \text{ donde } b_{ij} = \begin{cases} 1 & \text{si } i=j \\ 0 & \text{si } i\neq j \end{cases}$$

> **Teorema:** sea $A$ una matriz cuadrada de $n\times n$. Entonces $AI_n = I_n A = A$. Es decir, $I_n$ conmuta con toda matriz de $n\times n$ y la deja sin cambio después de la multiplicación por la derecha o por la izquierda (funciona como el número 1 para los reales).

- **Transpuesta** $A^t$: matriz cuyos renglones son las columnas de $A$ y cuyas columnas son los renglones de $A$.

$$A = \begin{bmatrix} a_{11} & a_{12} & \cdots & a_{1n} \\ a_{21} & a_{22} & \cdots & a_{2n} \\ \vdots & \vdots & \ddots & \vdots \\ a_{m1} & a_{m2} & \cdots & a_{mn} \end{bmatrix} \quad\Rightarrow\quad A^t = \begin{bmatrix} a_{11} & a_{21} & \cdots & a_{m1} \\ a_{12} & a_{22} & \cdots & a_{m2} \\ \vdots & \vdots & \ddots & \vdots \\ a_{1n} & a_{2n} & \cdots & a_{mn} \end{bmatrix}$$

**Propiedades de la transpuesta:**
1. $(A^t)^t = A$
2. $(AB)^t = B^t A^t$
3. Si $A$ y $B$ son de $n\times m$, entonces $(A+B)^t = A^t + B^t$

- **Matriz simétrica**: $A$ (cuadrada de $n\times n$) se denomina simétrica si $A^t = A$ (las columnas de $A$ son también los renglones de $A$).
- **Matriz antisimétrica**: se denomina antisimétrica si $A^t = -A$.

### Sistemas de $m$ ecuaciones lineales con $n$ incógnitas

**Definición.** El sistema general $m\times n$ de $m$ ecuaciones con $n$ incógnitas:

$$\begin{aligned} a_{11}x_1 + a_{12}x_2 + \cdots + a_{1n}x_n &= b_1 \\ a_{21}x_1 + a_{22}x_2 + \cdots + a_{2n}x_n &= b_2 \\ &\vdots \\ a_{m1}x_1 + a_{m2}x_2 + \cdots + a_{mn}x_n &= b_m \end{aligned}$$

El problema consiste en encontrar todos los conjuntos $[x_1, x_2, \dots, x_n]$ que satisfacen cada una de las $m$ ecuaciones.

**Matriz de coeficientes** $A$ y **vector de resultados** $B$:

$$A = \begin{pmatrix} a_{11} & a_{12} & \dots & a_{1n} \\ a_{21} & a_{22} & \dots & a_{2n} \\ \vdots & \vdots & & \vdots \\ a_{m1} & a_{m2} & \dots & a_{mn} \end{pmatrix} \qquad B = \begin{bmatrix} b_1 \\ b_2 \\ \vdots \\ b_m \end{bmatrix}$$

**Matriz aumentada** $[A \vdots B]$:

$$[A \vdots B] = \begin{bmatrix} a_{11} & a_{12} & \cdots & a_{1n} & \vdots & b_1 \\ a_{21} & a_{22} & \cdots & a_{2n} & \vdots & b_2 \\ \vdots & \vdots & \cdots & \vdots & \vdots & \vdots \\ a_{m1} & a_{m2} & \cdots & a_{mn} & \vdots & b_m \end{bmatrix}$$

**Sistemas equivalentes**: un sistema es equivalente a otro si cualquier solución de un sistema es solución del otro y viceversa.

**Sistemas inconsistentes y consistentes**: un sistema es *inconsistente* si no tiene solución y *consistente* cuando tiene solución.

**Operaciones elementales por renglones** (para llevar la matriz aumentada a una equivalente):
1. Multiplicar (o dividir) un renglón por un número diferente de cero: $R_i \to cR_i$
2. Sumar un múltiplo de un renglón a otro renglón: $R_j \to R_j + cR_i$
3. Intercambiar dos renglones: $R_i \leftrightarrow R_j$
4. A → B: matrices aumentadas equivalentes

**Forma escalonada**: una matriz está en forma escalonada si se cumplen las reglas (i), (ii), (iii) siguientes.

**Forma escalonada reducida por renglones y pivote**: además de (i)-(iii) se cumple (iv). Una matriz está en la forma escalonada reducida por renglones si:
- i) Todos los renglones cuyos elementos son cero aparecen hasta la parte inferior de la matriz.
- ii) El primer número diferente de cero en cualquier renglón (no todo cero) es 1, comenzando por la izquierda.
- iii) Si dos renglones sucesivos tienen elementos distintos de cero, el primer 1 del renglón de abajo está más a la derecha que el primer 1 del renglón de arriba.
- iv) Cualquier columna que contiene el primer 1 de un renglón tiene ceros en el resto de sus elementos. Ese primer número distinto de cero se llama **pivote** para ese renglón.

*Nota:* la forma escalonada por renglones de una matriz no es única (una matriz puede ser equivalente, en sus renglones, a más de una matriz en forma escalonada).

**Métodos de solución:**
- **Eliminación de Gauss-Jordan**: se reduce la matriz a la forma escalonada reducida y se obtiene directamente la solución.
- **Eliminación Gaussiana**: mediante operaciones elementales se lleva la matriz aumentada a la forma escalonada por renglones, se despeja la última incógnita y se usa sustitución hacia atrás para las demás.

**Ejercicio propuesto**: resolver por Gauss y Gauss-Jordan
$$2x+4y+6z=12,\quad 4x+5y+6z=15,\quad 3x+y-6z=-2$$

### Definición de matriz inversa y sus propiedades

Sean $A$ y $B$ dos matrices de $n\times n$. Suponga que $AB = BA = I_n$. Entonces $B$ se llama la inversa de $A$ y se denota por $A^{-1}$:

$$AA^{-1} = A^{-1}A = I_n$$

Si $A$ tiene inversa se dice que es **invertible**.

- **Observación 1**: de la definición se deduce que $(A^{-1})^{-1} = A$ si $A$ es invertible.
- **Observación 2**: esta definición no establece que toda matriz cuadrada tenga inversa — existen muchas matrices cuadradas que no tienen inversa.

**Matriz singular y no singular**: una matriz cuadrada que no es invertible se llama **singular**, y una matriz invertible se llama **no singular**.

**Teorema (unicidad de la inversa)**: si una matriz $A$ es invertible, entonces su inversa es única.
> *Demostración:* suponga que $B$ y $C$ son dos inversas de $A$. Por definición $AB=BA=I$ y $AC=CA=I$. Por asociatividad, $B(AC) = (BA)C$. Entonces $B = BI = B(AC) = (BA)C = IC = C$. Por lo tanto $B=C$.

**Teorema**: sean $A$ y $B$ dos matrices de $n\times n$ invertibles. Entonces $AB$ es invertible y
$$(AB)^{-1} = B^{-1}A^{-1}$$
> *Demostración:* $B^{-1}A^{-1} = (AB)^{-1}$ si y sólo si $B^{-1}A^{-1}(AB) = (AB)(B^{-1}A^{-1}) = I$, ya que $B^{-1}A^{-1}(AB) = B^{-1}(A^{-1}A)B = B^{-1}IB = B^{-1}B = I$ y $(AB)(B^{-1}A^{-1}) = A(B B^{-1})A^{-1} = A^{-1}IA = A^{-1}A = I$.

**Nota**: además se cumple que $(ABC)^{-1} = C^{-1}B^{-1}A^{-1}$.

### Cálculo de la matriz inversa

Para calcular la inversa: sea $A = \begin{bmatrix} a_{11} & a_{12} \\ a_{21} & a_{22} \end{bmatrix}$ y $A^{-1} = \begin{bmatrix} b_{11} & b_{12} \\ b_{21} & b_{22} \end{bmatrix}$, de $AA^{-1}=I$ resultan dos sistemas (uno por columna de $A^{-1}$), cuyas matrices aumentadas se combinan en la **forma compacta**:

$$\left[\begin{array}{cc:cc} a_{11} & a_{12} & 1 & 0 \\ a_{21} & a_{22} & 0 & 1 \end{array}\right]$$

**Procedimiento para encontrar la inversa de una matriz cuadrada $A$:**
1. Se escribe la matriz aumentada $(A \mid I)$.
2. Se utiliza la reducción por renglones para poner la matriz $A$ en su forma escalonada reducida por renglones.
3. Se decide si $A$ es invertible:
   - a) Si la forma escalonada reducida de $A$ es la matriz identidad $I$, entonces $A^{-1}$ es la matriz que queda a la derecha de la barra vertical.
   - b) Si la reducción de $A$ conduce a un renglón de ceros a la izquierda de la barra vertical, entonces $A$ no es invertible.

**Nota** (equivalente): una matriz $A$ de $n\times n$ es invertible si y sólo si su forma escalonada reducida por renglones es la matriz identidad, es decir, si tiene $n$ pivotes.

**Ejemplo resuelto** — Calcular $A^{-1}$ para $A = \begin{bmatrix} 2 & -1 & 4 \\ 0 & 1 & 5 \\ 6 & 3 & -4 \end{bmatrix}$:

$$A^{-1} = \begin{bmatrix} \dfrac{19}{92} & -\dfrac{2}{23} & \dfrac{9}{92} \\[4pt] -\dfrac{15}{46} & \dfrac{8}{23} & \dfrac{5}{46} \\[4pt] \dfrac{3}{46} & \dfrac{3}{23} & -\dfrac{1}{46} \end{bmatrix}$$

*Ejercicio adicional propuesto (sin resolver en la presentación):* calcular $A^{-1}$ para $A = \begin{bmatrix} 3 & -1 \\ 2 & 1 \end{bmatrix}$.

### Sistemas homogéneos

Un sistema general de $m\times n$ ecuaciones lineales se llama **homogéneo** si todas las constantes $b_1, b_2, \dots, b_n$ son cero:

$$\begin{aligned} a_{11}x_1 + a_{12}x_2 + \cdots + a_{1n}x_n &= 0 \\ a_{21}x_1 + a_{22}x_2 + \cdots + a_{2n}x_n &= 0 \\ &\vdots \\ a_{m1}x_1 + a_{m2}x_2 + \cdots + a_{mn}x_n &= 0 \end{aligned}$$

En un sistema homogéneo siempre se satisface $x_1=x_2=\cdots=x_n=0$, llamada **solución trivial** o solución cero.

Sólo existen dos posibilidades:
- i) La solución trivial es la única solución.
- ii) Además de la trivial, existe un número infinito de soluciones.

**Ejercicios propuestos** (resolver por Gauss-Jordan):
- $2x+4y+6z=0,\ 4x+5y+6z=0,\ 3x+y-2z=0$
- $x+2y-z=0,\ 3x-3y+2z=0,\ -x+11y+6z=0$
- $x+2y-z=0,\ 3x-3y+2z=0,\ -x-11y+6z=0$
- $2x-4y+2z=0,\ x-2y+z=0,\ 4x-8y+4z=0$
- Sistema no homogéneo relacionado: $-3x+4y-5z=-4,\ 2x-y+2z=3,\ x+y+z=3$

### Determinantes

**Determinante de orden 2.** Sea $A$ una matriz de $2\times 2$:
$$A = \begin{bmatrix} a_{11} & a_{12} \\ a_{21} & a_{22} \end{bmatrix} \qquad |A| = \det(A) = a_{11}a_{22} - a_{12}a_{21}$$

**Determinante de orden 3.** Sea $A$ una matriz de $3\times 3$:
$$A = \begin{pmatrix} a_{11} & a_{12} & a_{13} \\ a_{21} & a_{22} & a_{23} \\ a_{31} & a_{32} & a_{33} \end{pmatrix}$$
$$|A| = a_{11}\begin{vmatrix} a_{22} & a_{23} \\ a_{32} & a_{33} \end{vmatrix} - a_{12}\begin{vmatrix} a_{21} & a_{23} \\ a_{31} & a_{33} \end{vmatrix} + a_{13}\begin{vmatrix} a_{21} & a_{22} \\ a_{31} & a_{32} \end{vmatrix}$$
$$\det(A) = a_{11}a_{22}a_{33} + a_{21}a_{32}a_{13} + a_{31}a_{12}a_{23} - a_{21}a_{12}a_{33} - a_{11}a_{32}a_{23} - a_{31}a_{22}a_{13}$$

#### Determinante de orden $n$: menor y cofactor

**Menor**: sea $A$ una matriz de $n\times n$; $M_{ij}$ es la matriz de $(n-1)\times(n-1)$ que se obtiene de $A$ eliminando el renglón $i$ y la columna $j$. Se llama **menor $ij$** de $A$.

**Cofactor**: el cofactor $ij$ de $A$, denotado $A_{ij}$, está dado por
$$A_{ij} = (-1)^{i+j}|M_{ij}|$$

**Ejemplo resuelto** — sea $A = \begin{bmatrix} -1 & 3 & 5 & 6 \\ 2 & 4 & 0 & 3 \\ 1 & 5 & 9 & -2 \\ 4 & 0 & 2 & 7 \end{bmatrix}$. Los cofactores del primer renglón son $A_{11}=298$, $A_{12}=-32$, $A_{13}=-50$, $A_{14}=-156$.

**Expansión por cofactores** (renglón 1): $\det(A) = a_{11}A_{11} + a_{12}A_{12} + \cdots + a_{1n}A_{1n}$. Para la matriz anterior:
$$\det(A) = -1(298) + 3(-32) + 5(-50) + 6(-156) = -1580$$

*Nota:* el determinante se puede calcular expandiendo por cofactores en **cualquier** renglón o columna:
$$\det(A) = \sum_{i=1}^n a_{ij}A_{ij} = \sum_{j=1}^n a_{ji}A_{ji}$$
(en el ejemplo, expandir por el renglón 2, 3 o 4 también da $\det(A) = -1580$).

#### Propiedades de los determinantes

1. Si $A$ es triangular superior o inferior, $\det(A) = a_{11}a_{22}\cdots a_{nn}$ (producto de la diagonal).
2. Si $A$ y $B$ son de $n\times n$, entonces $\det(AB) = \det(A)\det(B)$.
3. $\det(A^t) = \det(A)$.
4. Si cualquier renglón (o columna) es cero, $\det(A) = 0$.
5. Si el renglón $i$ (columna $j$) se multiplica por un escalar $c$, el determinante también se multiplica por $c$: $|B| = c|A|$.
6. Si $C$ tiene el renglón $i$ igual a la suma de los renglones $i$ de $A$ y $B$ (los demás renglones iguales), entonces $\det(C) = \det(A) + \det(B)$.
7. Intercambiar dos renglones (o columnas) distintos multiplica $\det(A)$ por $-1$.
8. Si $A$ tiene 2 renglones o columnas iguales, $\det(A) = 0$.
9. Si un renglón (o columna) es múltiplo de otro, $\det(A) = 0$.
10. Si se suma un múltiplo escalar de un renglón (columna) a otro renglón (columna), $\det(A)$ no cambia — esto permite calcular determinantes grandes reduciendo a forma triangular.
11. Si $A$ es de $n\times n$: $a_{i1}A_{j1} + a_{i2}A_{j2} + \cdots + a_{in}A_{jn} = 0$ si $i\neq j$.
12. $A$ (de $n\times n$) es invertible si y sólo si $\det(A) \neq 0$.
13. Si $A$ es invertible, $\det(A^{-1}) = \dfrac{1}{\det(A)}$.

**Ejemplo resuelto** (propiedad 10, reducción a triangular) — $A = \begin{bmatrix} 1 & -1 & 2 \\ 3 & 1 & 4 \\ 0 & -2 & 5\end{bmatrix}$: con $R_2\to R_2-3R_1$ y $R_3\to R_3+\tfrac12 R_2$ se llega a $\begin{bmatrix}1&-1&2\\0&4&-2\\0&0&4\end{bmatrix}$, de donde $\det(A) = 1\cdot4\cdot4 = 16$.

#### Matriz de cofactores y matriz adjunta

Si $A=(a_{ij})$ es de $n\times n$, la **matriz de cofactores** es $B=(b_{ij})$ con $b_{ij}=A_{ij}$. La **adjunta** de $A$ es la transpuesta de esa matriz de cofactores:
$$\mathrm{Adj}(A) = B^t = \begin{bmatrix} A_{11} & A_{21} & \cdots & A_{n1} \\ A_{12} & A_{22} & \cdots & A_{n2} \\ \vdots & & \ddots & \vdots \\ A_{1n} & A_{2n} & \cdots & A_{nn} \end{bmatrix}$$

**Propiedades:**
1. $A\cdot\mathrm{Adj}(A) = \det(A)\, I$
2. $A^{-1} = \dfrac{1}{\det(A)}\mathrm{Adj}(A)$

**Ejemplo resuelto** — para la matriz $A$ del ejemplo anterior ($\det(A) = -1580$), la matriz de cofactores es
$$B = \begin{bmatrix} 298 & -32 & -50 & -156 \\ -86 & -346 & 200 & -8 \\ -110 & -20 & -130 & 100 \\ -250 & 170 & -80 & -60 \end{bmatrix} \Rightarrow \mathrm{Adj}(A)=B^t=\begin{bmatrix} 298 & -86 & -110 & -250 \\ 32 & -346 & -20 & 170 \\ -50 & 200 & -130 & -80 \\ -156 & -8 & 100 & -60\end{bmatrix}$$
$$A^{-1} = \frac{1}{-1580}\begin{bmatrix} 298 & -86 & -110 & -250 \\ 32 & -346 & -20 & 170 \\ -50 & 200 & -130 & -80 \\ -156 & -8 & 100 & -60\end{bmatrix}$$

#### Regla de Cramer

Un sistema de ecuaciones en forma matricial $Ax=B$ con solución única ($\det(A)\neq 0$) puede resolverse mediante $D_i = \det(A_i)$, donde $A_i$ es la matriz que resulta de sustituir la columna $i$ de $A$ por el vector $B$. Sea $D=\det(A)$:
$$X = \begin{bmatrix}x_1\\x_2\\\vdots\\x_n\end{bmatrix} = \begin{bmatrix}D_1/D\\D_2/D\\\vdots\\D_n/D\end{bmatrix}$$

**Ejemplo resuelto** — resolver $-3x-y=3,\ 2x+y=2$:
$$A=\begin{bmatrix}-3&-1\\2&1\end{bmatrix},\ D=|A|=-1 \qquad A_1=\begin{bmatrix}3&-1\\2&1\end{bmatrix},\ D_1=5 \qquad A_2=\begin{bmatrix}-3&3\\2&2\end{bmatrix},\ D_2=-12$$
$$x=\frac{D_1}{D}=\frac{5}{-1}=-5 \qquad y=\frac{D_2}{D}=\frac{-12}{-1}=12$$

#### Solución de sistemas usando la matriz inversa

De $Ax=B$: $A^{-1}Ax = A^{-1}B \Rightarrow Ix = A^{-1}B \Rightarrow x = A^{-1}B$.

**Ejemplo resuelto** — resolver $3x-2y=4,\ x+y=1$. La inversa de $\begin{bmatrix}3&-2\\1&1\end{bmatrix}$ es $\begin{bmatrix}1/5 & 2/5\\-1/5 & 3/5\end{bmatrix}$, entonces
$$\begin{bmatrix}x\\y\end{bmatrix} = \begin{bmatrix}1/5 & 2/5\\-1/5 & 3/5\end{bmatrix}\begin{bmatrix}4\\1\end{bmatrix} = \begin{bmatrix}6/5\\-1/5\end{bmatrix}$$

---

## Unidad 3: Espacios vectoriales

### Dependencia e independencia lineal

*(Fuente: Staley, Grossman — Álgebra Lineal, cap. Espacios Vectoriales)*

**Definición.** Sean $V_1, V_2, \dots, V_n$ vectores en un espacio vectorial $V$. Se dice que son **linealmente dependientes** si existen $n$ escalares $c_1, c_2, \dots, c_n$, no todos cero, tales que
$$c_1V_1 + c_2V_2 + \cdots + c_nV_n = 0$$
Si los vectores no son linealmente dependientes, se dice que son **linealmente independientes** (l.i.).

**Teorema**: dos vectores en un espacio vectorial $V$ son linealmente dependientes uno del otro si y sólo si uno es múltiplo escalar del otro.

**Teorema**: un conjunto de $n$ vectores en $\mathbb{R}^m$ es siempre linealmente dependiente si $n>m$.

**Teorema**: sea $A = \begin{pmatrix} a_{11} & a_{12} & \dots & a_{1n} \\ a_{21} & a_{22} & \dots & a_{2n} \\ \vdots & & & \vdots \\ a_{n1} & a_{n2} & \dots & a_{nn}\end{pmatrix}$. Entonces las columnas de $A$, consideradas como vectores, son linealmente dependientes si y sólo si el sistema $Ac=0$ (con $c=(c_1,c_2,\dots,c_n)^t$) tiene soluciones no triviales.

**Teorema**: sean $V_1, V_2, \dots, V_n$ vectores en $\mathbb{R}^n$ y $A$ la matriz de $n\times n$ cuyas columnas son $V_1,\dots,V_n$. Entonces $V_1,\dots,V_n$ son linealmente **independientes** si y sólo si la única solución del sistema homogéneo $Ax=0$ es la trivial $x=0$.

**Teorema**: sea $A$ una matriz de $n\times n$. Entonces $\det(A)\neq 0 \iff$ las columnas de $A$ son linealmente independientes.

**Teorema**: cualquier conjunto de $n$ vectores en $\mathbb{R}^n$ linealmente independiente genera a $\mathbb{R}^n$.

**Ejemplo resuelto** (ejercicio de la presentación) — analizar si $v_1=(2,-1,4)$, $v_2=(1,0,2)$, $v_3=(3,-1,5)$ generan $\mathbb{R}^3$. Se arma la matriz con estos vectores como columnas:
$$A = \begin{bmatrix} 2 & 1 & 3 \\ -1 & 0 & -1 \\ 4 & 2 & 5\end{bmatrix}$$
$$\det(A) = 2(0\cdot5-(-1)2) - 1((-1)5-(-1)4) + 3((-1)2-0\cdot4) = 2(2) - 1(-1) + 3(-2) = 4+1-6=-1$$
Como $\det(A)=-1\neq 0$, los tres vectores son **linealmente independientes**; al ser 3 vectores l.i. en $\mathbb{R}^3$, **sí generan** $\mathbb{R}^3$.

*Nota*: el mismo concepto de dependencia/independencia lineal aplica a cualquier espacio vectorial, no sólo a $\mathbb{R}^n$ — la presentación propone también analizar matrices (p. ej. $M_1=\begin{bmatrix}2&-1&3\\3&1&-1\end{bmatrix}$, $M_2=\begin{bmatrix}2&3&0\\2&3&0\end{bmatrix}$, $M_3=\begin{bmatrix}1&2&1\\1&2&1\end{bmatrix}$) y polinomios (p. ej. $x-2x^2,\ x^2-4x,\ -7x+8x^2$) como vectores del espacio correspondiente, usando exactamente la misma definición de combinación lineal igualada a cero.

### Base y dimensión

*(Fuente: Staley, Grossman — Álgebra Lineal, cap. Espacios Vectoriales)*

**Base**: un conjunto finito de vectores $\{V_1, V_2, \dots, V_n\}$ es una **base** para un espacio vectorial $V$ si:
1. $\{V_1, V_2, \dots, V_n\}$ es linealmente independiente (L.I.).
2. $\{V_1, V_2, \dots, V_n\}$ genera a $V$.

**Teorema**: si $\{V_1,\dots,V_n\}$ es una base de $V$ y $v\in V$, entonces existe un conjunto **único** de escalares $c_1,\dots,c_n$ tales que $v = c_1V_1+c_2V_2+\cdots+c_nV_n$.

**Teorema**: sean $S_1=\{U_1,U_2,\dots,U_m\}$ y $S_2=\{V_1,V_2,\dots,V_n\}$ dos bases de un espacio vectorial $V$; entonces $m=n$ — es decir, cualesquiera dos bases de un mismo espacio vectorial tienen el mismo número de vectores.

**Dimensión**: si $V$ tiene una base con un número finito de elementos, la **dimensión** de $V$, $\dim(V)$, es el número de vectores en todas las bases de $V$, y se dice que $V$ es de **dimensión finita** (en caso contrario, de **dimensión infinita**). Si $V=\{0\}$, se dice que $V$ tiene dimensión cero.

**Ejemplo resuelto** (ejercicio de la presentación) — encontrar una base para el subespacio $\pi = \left\{\begin{pmatrix}x\\y\\z\end{pmatrix} : 2x-y+3z=0\right\}$ y determinar su dimensión.

Se despeja $y=2x+3z$ y se parametriza con $x=s$, $z=t$:
$$\begin{pmatrix}x\\y\\z\end{pmatrix} = \begin{pmatrix}s\\2s+3t\\t\end{pmatrix} = s\begin{pmatrix}1\\2\\0\end{pmatrix} + t\begin{pmatrix}0\\3\\1\end{pmatrix}$$
Los vectores $(1,2,0)$ y $(0,3,1)$ generan $\pi$ y son L.I. (ninguno es múltiplo escalar del otro), por lo que forman una **base** de $\pi$. Como la base tiene 2 elementos, $\dim(\pi) = 2$ (un plano que pasa por el origen dentro de $\mathbb{R}^3$).

*(Ejercicios adicionales propuestos en la presentación, sin resolver: hallar una base para el espacio solución de $x_1+2x_2-x_3+2x_4=0,\ 3x_1+7x_2+x_3+4x_4=0$; y hallar la dimensión de $\beta=\{(x,y,z): x=-5t,\ y=2t,\ z=3t\}$ — este último es una recta que pasa por el origen, generada por un solo vector $(-5,2,3)$, por lo que $\dim(\beta)=1$.)*

---

## Unidad 4: Transformaciones lineales

### Transformaciones lineales

**Definición**: sean $V$ y $W$ espacios vectoriales reales. Una **transformación lineal** $T$ de $V$ en $W$ es una función que asigna a cada vector $v\in V$ un vector único $Tv\in W$ y que satisface, para cada $u,v\in V$ y cada escalar $\alpha$:
$$T(u+v) = Tu + Tv \qquad\qquad T(\alpha v) = \alpha Tv$$

**Notación**: se escribe $T:V\to W$ para indicar que $T$ toma el espacio vectorial $V$ (su dominio) y lo lleva al espacio vectorial $W$ (un subconjunto de $W$ es su imagen). $Tv$ y $T(v)$ denotan lo mismo — "$T$ de $v$" — de forma análoga a la notación funcional $f(x)$.

**Ejemplo resuelto** — sea $T:\mathbb{R}^2\to\mathbb{R}^3$ definida por $T\begin{pmatrix}x\\y\end{pmatrix} = \begin{bmatrix}x+y\\x-y\\3y\end{bmatrix}$.

**A) ¿Es $T$ lineal?** Para $u=(x_1,y_1)$, $v=(x_2,y_2)$:
$$T(u+v) = \begin{bmatrix}(x_1+x_2)+(y_1+y_2)\\(x_1+x_2)-(y_1+y_2)\\3(y_1+y_2)\end{bmatrix} = \begin{bmatrix}x_1+y_1\\x_1-y_1\\3y_1\end{bmatrix}+\begin{bmatrix}x_2+y_2\\x_2-y_2\\3y_2\end{bmatrix} = Tu+Tv$$
y $T(\alpha v) = (\alpha x+\alpha y,\ \alpha x-\alpha y,\ 3\alpha y) = \alpha Tv$. Por lo tanto **$T$ es lineal**.

**B) Evaluar $T\binom{2}{-3}$:**
$$T\begin{pmatrix}2\\-3\end{pmatrix} = \begin{bmatrix}2+(-3)\\2-(-3)\\3(-3)\end{bmatrix} = \begin{bmatrix}-1\\5\\-9\end{bmatrix}$$

#### Transformaciones especiales

- **Transformación cero**: $T:V\to W$ definida por $T(v)=0$ para todo $v\in V$.
- **Transformación identidad**: $I:V\to V$ definida por $I(v)=v$ para todo $v\in V$.
- **Transformación de reflexión** (respecto al eje $y$, en $\mathbb{R}^2$): $T:\mathbb{R}^2\to\mathbb{R}^2$ con $T\binom{x}{y} = \binom{-x}{y}$.
- **Transformación de rotación** (ángulo $\theta$, en $\mathbb{R}^2$): $T:\mathbb{R}^2\to\mathbb{R}^2$ con
$$T\begin{pmatrix}x\\y\end{pmatrix} = \begin{pmatrix}x\cos\theta - y\sin\theta \\ y\cos\theta + x\sin\theta\end{pmatrix}$$

**Representación matricial**: toda transformación lineal $T:\mathbb{R}^n\to\mathbb{R}^m$ puede representarse mediante una matriz $A_T$ de $m\times n$ tal que $Tv = A_T v$ para todo $v\in\mathbb{R}^n$ — por ejemplo, la matriz de la rotación anterior es $A_T=\begin{bmatrix}\cos\theta & -\sin\theta\\ \sin\theta & \cos\theta\end{bmatrix}$.

![[Algebra Matricial transformacion lineal-20260829.png]]

### Núcleo e imagen de una transformación lineal

**Definición.** Sean $V$ y $W$ dos espacios vectoriales y sea $T:V\to W$ una transformación lineal. Entonces:
- El **núcleo** de $T$, denotado $\mathrm{Nu}\,T$, está dado por $\mathrm{Nu}\,T = \{v\in V : T(v)=0\}$.
- La **imagen** de $T$, denotada $\mathrm{Im}\,T$, está dada por $\mathrm{Im}\,T = \{w\in W \mid T(v)=w\ \forall v\in V\}$.

**Teorema 4**: si $T:V\to W$ es una transformación lineal, entonces (i) $\mathrm{Nu}\,T$ es un subespacio de $V$, y (ii) $\mathrm{Im}\,T$ es un subespacio de $W$.

**Ejemplos resueltos** (ejercicios de la presentación: "obtenga el núcleo e imagen de...")

1. **$T(V) = 0$** (transformación cero, $T:V\to W$): todo vector se manda a $0$, así que $\mathrm{Nu}\,T = V$ (todo el espacio) e $\mathrm{Im}\,T = \{0\}$.
2. **$T:V\to V$ dada por $T(v)=v$** (transformación identidad): ningún vector distinto de cero se anula, así que $\mathrm{Nu}\,T = \{0\}$; todo vector de $V$ es imagen de sí mismo, así que $\mathrm{Im}\,T = V$.
3. **$T:\mathbb{R}^3\to\mathbb{R}^3$ dada por $T\begin{pmatrix}x\\y\\z\end{pmatrix} = \begin{pmatrix}x\\y\\0\end{pmatrix}$** (proyección sobre el plano $xy$): $T(v)=0 \iff x=0,\ y=0$ (con $z$ libre), así que $\mathrm{Nu}\,T = \{(0,0,z): z\in\mathbb{R}\}$ es el eje $z$ (una recta, subespacio de dimensión 1); y como el resultado siempre tiene tercera componente $0$, $\mathrm{Im}\,T = \{(x,y,0): x,y\in\mathbb{R}\}$ es el plano $xy$ (subespacio de dimensión 2).

*Nota (resultado general asociado, no explícito en esta presentación pero estándar del tema):* si $\mathrm{Nu}\,T$ e $\mathrm{Im}\,T$ tienen dimensión finita, se definen la **nulidad** $\nu(T)=\dim(\mathrm{Nu}\,T)$ y el **rango** $\rho(T)=\dim(\mathrm{Im}\,T)$, y se cumple el **teorema de la dimensión**: $\nu(T)+\rho(T) = \dim(V)$ — verificable en el ejemplo 3: $\nu(T)=1$, $\rho(T)=2$, $\dim(\mathbb{R}^3)=3=1+2$. ✓

---

## Unidad 5: Valores y vectores característicos

**Definición**: sea $A$ una matriz de $n\times n$ con componentes reales. El número $\lambda$ (real o complejo) se denomina **valor característico** de $A$ si existe un vector $v$ diferente de cero en $\mathbb{C}^n$ tal que
$$Av = \lambda v$$
El vector $v\neq 0$ se denomina **vector característico** de $A$ correspondiente al valor característico $\lambda$.

*Nota terminológica*: los valores y vectores característicos también se denominan valores y vectores **propios**, o **eigenvalores** y **eigenvectores** (del alemán *eigen*, "propio").

**Teorema**: sea $A$ una matriz de $n\times n$. Entonces $\lambda$ es un valor característico de $A$ si y sólo si
$$p(\lambda) = \det(A-\lambda I) = 0$$
A esta ecuación se le llama **ecuación característica** de $A$, y a $p(\lambda)=\det(A-\lambda I)$ el **polinomio característico** (de grado $n$ en $\lambda$).

**Notas:**
- Los valores característicos de una matriz **real** ocurren en pares complejos conjugados, y los vectores característicos correspondientes son también complejos conjugados entre sí.
- Los valores característicos de una matriz **triangular** son las componentes de su diagonal principal.

**Procedimiento para hallar valores y vectores característicos:**
1. Se calcula el polinomio característico $\det(A-\lambda I)$.
2. Se hallan sus raíces $\lambda_1, \lambda_2, \dots, \lambda_n$ (los valores característicos, contando multiplicidad).
3. Para cada $\lambda_i$, se resuelve el sistema homogéneo $(A-\lambda_i I)v = 0$; las soluciones no triviales son los vectores característicos asociados a $\lambda_i$ (el conjunto de todas ellas, junto con el vector cero, forma el **espacio característico** de $\lambda_i$).

**Ejemplo resuelto** — hallar los valores y vectores característicos de $A=\begin{bmatrix}4&2\\1&3\end{bmatrix}$:
$$\det(A-\lambda I) = \begin{vmatrix}4-\lambda & 2 \\ 1 & 3-\lambda\end{vmatrix} = (4-\lambda)(3-\lambda) - 2 = \lambda^2 - 7\lambda + 10 = (\lambda-5)(\lambda-2) = 0$$
Los valores característicos son $\lambda_1=5$ y $\lambda_2=2$.

- Para $\lambda_1=5$: $(A-5I)v=0 \Rightarrow \begin{bmatrix}-1&2\\1&-2\end{bmatrix}\begin{bmatrix}x\\y\end{bmatrix}=0 \Rightarrow x=2y$, es decir $v_1 = \begin{bmatrix}2\\1\end{bmatrix}$ (y cualquier múltiplo escalar).
- Para $\lambda_2=2$: $(A-2I)v=0 \Rightarrow \begin{bmatrix}2&2\\1&1\end{bmatrix}\begin{bmatrix}x\\y\end{bmatrix}=0 \Rightarrow x=-y$, es decir $v_2 = \begin{bmatrix}-1\\1\end{bmatrix}$ (y cualquier múltiplo escalar).

**Nota**: si $A$ es una matriz triangular (superior o inferior), sus valores característicos son precisamente los elementos de su diagonal principal.

![[Algebra Matricial eigenvectores-20260829.png]]

---

## Operaciones con vectores y matrices

*(Fuente: presentación "Operaciones con vectores y matrices", Unidad II: Cálculo matricial y sistemas de ecuaciones lineales — se retoman aquí sólo los productos vectorial y matricial que no estaban ya cubiertos en la Unidad 1-2.)*

### Producto escalar (producto punto) de vectores

Sean $\mathbf{a}=\begin{bmatrix}a_1\\a_2\\\vdots\\a_n\end{bmatrix}$ y $\mathbf{b}=\begin{bmatrix}b_1\\b_2\\\vdots\\b_n\end{bmatrix}$ dos vectores. El **producto escalar** de $\mathbf{a}$ y $\mathbf{b}$, denotado $\mathbf{a}\cdot\mathbf{b}$, está dado por
$$\mathbf{a}\cdot\mathbf{b} = a_1b_1+a_2b_2+\cdots+a_nb_n$$
Por el uso del punto también se le llama **producto punto** o **producto interno**; el resultado es un escalar (número), de ahí su nombre. *Nota*: para poder tomar $\mathbf{a}\cdot\mathbf{b}$, ambos vectores deben tener el mismo número de componentes. Representado como vector renglón por vector columna: $(a_1,a_2,\dots,a_n)\begin{bmatrix}b_1\\b_2\\\vdots\\b_n\end{bmatrix} = a_1b_1+\cdots+a_nb_n$.

**Teorema (propiedades del producto escalar)**: sean $\mathbf{a},\mathbf{b},\mathbf{c}$ tres vectores de dimensión $n$ y $\alpha$ un escalar. Entonces:
- $\mathbf{a}\cdot\mathbf{0}=\mathbf{0}$
- $\mathbf{a}\cdot\mathbf{b}=\mathbf{b}\cdot\mathbf{a}$ (ley conmutativa)
- $\mathbf{a}\cdot(\mathbf{b}+\mathbf{c}) = \mathbf{a}\cdot\mathbf{b}+\mathbf{a}\cdot\mathbf{c}$ (ley distributiva)
- $(\alpha\mathbf{a})\cdot\mathbf{b} = \alpha(\mathbf{a}\cdot\mathbf{b})$

**Ejemplo resuelto** — $\mathbf{a}=\begin{bmatrix}-4\\-2\\1\\3\end{bmatrix}$, $\mathbf{b}=\begin{bmatrix}3\\-1\\2\\5\end{bmatrix}$:
$$\mathbf{a}\cdot\mathbf{b} = (-4)(3)+(-2)(-1)+(1)(2)+(3)(5) = -12+2+2+15 = 7$$

### Producto de dos matrices (repaso con notación vectorial)

Sean $A=(a_{ij})$ de $m\times n$ y $B=(b_{ij})$ de $n\times p$. El producto $AB$ es la matriz $C=(c_{ij})$ de $m\times p$ dada por
$$c_{ij} = (\text{renglón } i \text{ de } A)\cdot(\text{columna } j \text{ de } B) = a_{i1}b_{1j}+a_{i2}b_{2j}+\cdots+a_{in}b_{nj}$$
$A$ y $B$ son **compatibles bajo la multiplicación** sólo si el número de columnas de $A$ es igual al número de renglones de $B$ — de lo contrario los vectores renglón/columna correspondientes no tienen el mismo número de componentes y el producto punto no está definido.

**Ejemplo resuelto** — $A=\begin{bmatrix}4&1\\2&-3\end{bmatrix}$, $B=\begin{bmatrix}5&4\\-1&2\end{bmatrix}$:
$$AB = \begin{bmatrix}(4)(5)+(1)(-1) & (4)(4)+(1)(2) \\ (2)(5)+(-3)(-1) & (2)(4)+(-3)(2)\end{bmatrix} = \begin{bmatrix}19 & 18\\13 & 2\end{bmatrix}$$

### Producto cruz vectorial (sólo en $\mathbb{R}^3$)

Sean $\mathbf{u}=a_1\mathbf{i}+b_1\mathbf{j}+c_1\mathbf{k}$ y $\mathbf{v}=a_2\mathbf{i}+b_2\mathbf{j}+c_2\mathbf{k}$. El **producto cruz** (cruz vectorial) de $\mathbf{u}$ y $\mathbf{v}$, denotado $\mathbf{u}\times\mathbf{v}$, es el nuevo vector
$$\mathbf{u}\times\mathbf{v} = (b_1c_2-c_1b_2)\mathbf{i} + (c_1a_2-a_1c_2)\mathbf{j} + (a_1b_2-b_1a_2)\mathbf{k}$$

**Teorema (propiedades del producto cruz)**: sean $\mathbf{u},\mathbf{v},\mathbf{w}$ vectores en $\mathbb{R}^3$ y $\alpha$ un escalar:
1. $\mathbf{u}\times\mathbf{0} = \mathbf{0}\times\mathbf{u} = \mathbf{0}$
2. $\mathbf{u}\times\mathbf{v} = -(\mathbf{v}\times\mathbf{u})$ (propiedad anticonmutativa)
3. $(\alpha\mathbf{u})\times\mathbf{v} = \alpha(\mathbf{u}\times\mathbf{v})$
4. $\mathbf{u}\times(\mathbf{v}+\mathbf{w}) = (\mathbf{u}\times\mathbf{v})+(\mathbf{u}\times\mathbf{w})$ (propiedad distributiva)
5. $(\mathbf{u}\times\mathbf{v})\cdot\mathbf{w} = \mathbf{u}\cdot(\mathbf{v}\times\mathbf{w})$ (**triple producto escalar** de $\mathbf{u},\mathbf{v},\mathbf{w}$)
6. $\mathbf{u}\cdot(\mathbf{u}\times\mathbf{v}) = \mathbf{v}\cdot(\mathbf{u}\times\mathbf{v}) = 0$ (es decir, $\mathbf{u}\times\mathbf{v}$ es ortogonal tanto a $\mathbf{u}$ como a $\mathbf{v}$)
7. Si $\mathbf{u}$ ni $\mathbf{v}$ son el vector cero, $\mathbf{u}$ y $\mathbf{v}$ son paralelos si y sólo si $\mathbf{u}\times\mathbf{v}=\mathbf{0}$.

**Ejemplo resuelto** — sean $A=(2,5,3)$, $B=(3,-1,4)$, $C=(5,-3,1)$, tres vectores en $\mathbb{R}^3$. Calcular $D = 2(A\times B) + (A\cdot C)B - 2(C\times B) + 5\big[(B\times A)\cdot(C\times A)\big](B\times C)$:

$$A\times B = (23,\ 1,\ -17) \qquad A\cdot C = (2)(5)+(5)(-3)+(3)(1) = -2 \qquad C\times B = (-11,-17,4)$$
$$B\times A = (-23,-1,17) \qquad C\times A = (-14,-13,31) \qquad (B\times A)\cdot(C\times A) = 862 \qquad B\times C = (11,17,-4)$$

Sustituyendo:
$$2(A\times B) = (46,2,-34) \qquad (A\cdot C)B = -2(3,-1,4) = (-6,2,-8) \qquad -2(C\times B) = (22,34,-8)$$
$$5\big[(B\times A)\cdot(C\times A)\big](B\times C) = 5(862)(11,17,-4) = 4310(11,17,-4) = (47410,\ 73270,\ -17240)$$
$$D = (46,2,-34)+(-6,2,-8)+(22,34,-8)+(47410,73270,-17240) = (47472,\ 73308,\ -17290)$$

*(Ejercicio análogo en la presentación, con otra combinación de productos escalar/cruz sobre vectores distintos $A=[5,2,4]$, $B=[-7,-1,-2]$, $C=[-7,-6,1]$, obtiene por el mismo procedimiento — calcular cada término y sumar componente a componente — el resultado $D=(406,\ 220,\ 8)$.)*

---

*(Nota: "Tarea Robot.pptx" (carpeta "Presentaciones") es una guía de proyecto/tarea manual — construir y nombrar un robot físico o dibujado (material: cartón, aluminio, plástico, plastilina), describir sus "cualidades" y presentar conclusiones de trabajo en equipo. No contiene teoría de álgebra matricial ni transformaciones lineales — es una actividad creativa independiente del temario — por lo que deliberadamente no se integró a este resumen.)*
