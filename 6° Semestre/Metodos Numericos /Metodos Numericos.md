# Métodos Numéricos

Resumen de: *Unidad I: Raíces de ecuaciones · Unidad II: Solución de sistemas de ecuaciones lineales · Unidad III: Interpolación · Unidad IV: Derivación e Integración Numéricas*

---

## Unidad I: Raíces de ecuaciones

### Introducción y métodos gráficos
Se define la **raíz** (o cero) de una ecuación como el valor de $x$ que hace $f(x) = 0$. Para la ecuación cuadrática $f(x) = ax^2+bx+c$ existe solución directa:

$$x = \frac{-b \pm \sqrt{b^2-4ac}}{2a}$$

Pero existen funciones —incluso tan simples como $f(x) = e^{-x} - x$— que no se pueden resolver analíticamente. Ahí entran los métodos numéricos.

**Método gráfico**: graficar $f(x)$ y observar dónde cruza el eje $x$ da una aproximación inicial de la raíz. Tiene valor práctico limitado (poco preciso), pero es útil para obtener valores iniciales de los métodos numéricos y para visualizar el comportamiento de la función.

> Ejemplo clásico del curso: hallar el coeficiente de arrastre $c$ para un paracaidista de masa $m=68.1\,kg$ con velocidad $40\,m/s$ tras $t=10\,s$ de caída libre, usando $f(c) = \dfrac{gm}{c}\left(1-e^{-\frac{c}{m}t}\right) - v$.

Los métodos que aprovechan que $f(x)$ cambia de signo alrededor de la raíz (necesitan dos valores iniciales que la encierren) se llaman **métodos cerrados o de intervalo**. Los que usan un solo valor inicial (o un par que no necesariamente encierra la raíz) se llaman **métodos abiertos**: convergen más rápido cuando convergen, pero pueden divergir.

### Método de Bisección
Si $f(x)$ es continua en $[x_l, x_u]$ y $f(x_l)\,f(x_u) < 0$, hay al menos una raíz real entre $x_l$ y $x_u$. El método de bisección (también llamado de corte binario, partición de intervalos o de Bolzano) divide el intervalo siempre a la mitad:

1. Elegir $x_l, x_u$ que encierren la raíz: $f(x_l)f(x_u) < 0$.
2. Calcular $x_r = \dfrac{x_l+x_u}{2}$.
3. Evaluar en qué subintervalo está la raíz:
   - Si $f(x_l)f(x_r) < 0$: la raíz está en $[x_l, x_r]$ → hacer $x_u = x_r$.
   - Si $f(x_l)f(x_r) > 0$: la raíz está en $[x_r, x_u]$ → hacer $x_l = x_r$.
   - Si $f(x_l)f(x_r) = 0$: $x_r$ es la raíz, termina.
4. Repetir desde el paso 2 hasta que el error sea aceptable.

**Criterio de paro sin conocer la raíz verdadera** (error relativo aproximado):

$$\varepsilon_a = \left|\frac{x_r^{nueva} - x_r^{anterior}}{x_r^{nueva}}\right|\times 100\%$$

El cálculo termina cuando $\varepsilon_a < \varepsilon_s$ (tolerancia prefijada).

**Pseudocódigo (FUNCTION Bisect)**:
```
FUNCTION Bisect(xl, xu, es, imax, xr, iter, ea)
  iter = 0
  DO
    xrold = xr
    xr = (xl + xu)/2
    iter = iter + 1
    IF xr ≠ 0 THEN
      ea = ABS((xr - xrold) / xr) * 100
    END IF
    test = f(xl) * f(xr)
    IF test < 0 THEN
      xu = xr
    ELSE IF test > 0 THEN
      xl = xr
    ELSE
      ea = 0
    END IF
    IF ea < es OR iter ≥ imax EXIT
  END DO
  Bisect = xr
END Bisect
```

### Método de la Falsa Posición (Regula Falsi)
La bisección ignora las magnitudes de $f(x_l)$ y $f(x_u)$: si $f(x_l)$ está mucho más cerca de cero, es lógico que la raíz esté más cerca de $x_l$. La falsa posición une $f(x_l)$ y $f(x_u)$ con una línea recta y toma como nueva aproximación la intersección de esa recta con el eje $x$ (por eso también se llama **interpolación lineal**):

$$x_r = x_u - \frac{f(x_u)(x_l-x_u)}{f(x_l)-f(x_u)}$$

El algoritmo es idéntico al de bisección, sustituyendo el paso 2 por esta fórmula, y usando el mismo criterio de error $\varepsilon_a$. Aunque suele converger más rápido que la bisección, en funciones donde un extremo permanece fijo mientras el otro converge lentamente (p. ej. $f(x)=x^{10}-1$ entre $x=0$ y $1.3$) la **bisección puede superar a la falsa posición**.

### Método de Newton-Raphson
Es la fórmula para localizar raíces más ampliamente utilizada. Si $x_i$ es el valor inicial, se traza la tangente a la curva en $[x_i, f(x_i)]$; el punto donde esa tangente cruza el eje $x$ es la nueva aproximación. De la pendiente $f'(x_i) = \dfrac{f(x_i)-0}{x_i-x_{i+1}}$ se despeja:

$$x_{i+1} = x_i - \frac{f(x_i)}{f'(x_i)}$$

![[Metodos Numericos U1 Newton-Raphson tangente-20260824153957.png]]

Es muy eficiente en general, pero falla en casos de **raíces múltiples** y también puede tener dificultades con raíces simples cuando la derivada es casi cero cerca de la raíz (ejemplo típico: $f(x) = x^{10}-1$ con $x_0=0.5$, donde la convergencia es muy lenta al inicio por la pendiente casi plana).

### Método de la Secante
Un problema del método de Newton-Raphson es que requiere evaluar la derivada, la cual a veces es difícil de calcular. Se puede aproximar mediante una diferencia dividida finita hacia atrás:

$$f'(x_i) \approx \frac{f(x_{i-1})-f(x_i)}{x_{i-1}-x_i}$$

Sustituyendo en la fórmula de Newton-Raphson se obtiene la **fórmula de la secante**:

$$x_{i+1} = x_i - \frac{f(x_i)(x_{i-1}-x_i)}{f(x_{i-1})-f(x_i)}$$

Requiere dos valores iniciales de $x$, pero **no** necesita que $f(x)$ cambie de signo entre ellos, por lo que no se clasifica como método cerrado.

### Comparación de los métodos de Unidad I

| Método | Tipo | Valores iniciales | Garantiza convergencia | Velocidad típica |
|---|---|---|---|---|
| Bisección | Cerrado | 2 (encierran la raíz) | Sí | Lenta pero robusta |
| Falsa posición | Cerrado | 2 (encierran la raíz) | Sí (con excepciones) | Media-rápida |
| Newton-Raphson | Abierto | 1 | No (puede divergir) | Rápida (cuadrática) si converge |
| Secante | Abierto | 2 (no necesitan encerrar la raíz) | No | Rápida (superlineal) |

---

## Unidad II: Solución de sistemas de ecuaciones lineales

### Introducción: métodos directos
Se busca resolver sistemas de la forma $[A][X]=[B]$:

$$a_{11}x_1+a_{12}x_2+\cdots+a_{1n}x_n = b_1 \\ a_{21}x_1+a_{22}x_2+\cdots+a_{2n}x_n = b_2 \\ \vdots \\ a_{n1}x_1+a_{n2}x_2+\cdots+a_{nn}x_n = b_n$$

**Método gráfico**: para 2 ecuaciones, despejar $x_2$ en función de $x_1$ en ambas y graficar; la intersección de las rectas es la solución. Válido solo para sistemas pequeños (2 incógnitas).

**Determinantes y regla de Cramer**: para un sistema $3\times3$, el determinante se calcula expandiendo por menores:

$$D = a_{11}\begin{vmatrix}a_{22}&a_{23}\\a_{32}&a_{33}\end{vmatrix} - a_{12}\begin{vmatrix}a_{21}&a_{23}\\a_{31}&a_{33}\end{vmatrix} + a_{13}\begin{vmatrix}a_{21}&a_{22}\\a_{31}&a_{32}\end{vmatrix}$$

La **regla de Cramer** expresa cada incógnita como el cociente de dos determinantes: el denominador es $D$, y el numerador es $D$ reemplazando la columna de coeficientes de esa incógnita por el vector de términos independientes $b_1,\dots,b_n$. Por ejemplo:

$$x_1 = \frac{\begin{vmatrix}b_1&a_{12}&a_{13}\\b_2&a_{22}&a_{23}\\b_3&a_{32}&a_{33}\end{vmatrix}}{D}$$

Es práctica para sistemas pequeños; para $n$ grande el cálculo de determinantes se vuelve muy costoso.

**Eliminación de incógnitas**: multiplicar las ecuaciones por constantes para que, al combinarlas (restarlas), se elimine una incógnita. Para un sistema $2\times2$:

$$x_1 = \frac{a_{22}b_1-a_{12}b_2}{a_{11}a_{22}-a_{12}a_{21}} \qquad x_2 = \frac{a_{11}b_2-a_{21}b_1}{a_{11}a_{22}-a_{12}a_{21}}$$

(equivalentes a la regla de Cramer para 2 ecuaciones). Esta idea generalizada a sistemas más grandes conduce a la eliminación de Gauss y, en particular, al método de Gauss-Jordan visto en el curso.

### Método de Gauss-Jordan
Es una variación de la eliminación de Gauss: al eliminar una incógnita, se elimina de **todas** las demás ecuaciones (no solo de las subsecuentes), y cada renglón se normaliza dividiéndolo entre su elemento pivote. El resultado final es la matriz identidad en vez de una matriz triangular, por lo que **no se requiere sustitución hacia atrás**.

**Pseudocódigo**:
```
DESDE i = 1 HASTA n
  cte = A(i,i)
  DESDE j = 1 HASTA n
    A(i,j) = A(i,j)/cte
  FIN
  B(i) = B(i)/cte
  DESDE j = i+1 HASTA n
    cte = A(j,i)
    DESDE k = 0 HASTA n
      A(j,k) = A(j,k) - cte*A(i,k)
    FIN
    B(j) = B(j) - cte*B(i)
  FIN
FIN
```

### Método de Jacobi
Es un **método iterativo**: en vez de resolver el sistema en un número fijo de pasos, se parte de un valor supuesto y se refina progresivamente. Para un sistema $3\times3$ con diagonal no nula, se despeja cada incógnita de su propia ecuación:

$$x_1 = \frac{b_1-a_{12}x_2-a_{13}x_3}{a_{11}} \qquad x_2 = \frac{b_2-a_{21}x_1-a_{23}x_3}{a_{22}} \qquad x_3 = \frac{b_3-a_{31}x_1-a_{32}x_2}{a_{33}}$$

Forma general para $n$ ecuaciones (iteración $k$, usando siempre valores de la iteración **anterior** $k-1$):

$$x_i^{k} = \frac{b_i - \displaystyle\sum_{j=1,\,j\neq i}^{n} a_{ij}\,x_j^{k-1}}{a_{ii}}$$

Criterio de convergencia (mismo formato que en bisección):

$$\varepsilon_{a,i} = \left|\frac{x_i^{k}-x_i^{k-1}}{x_i^{k}}\right|\times100\% < \varepsilon_s$$

> Ejemplo del curso: sistema de concentraciones en reactores en serie $17c_1-2c_2-3c_3=500$, $-5c_1+21c_2-2c_3=200$, $-5c_1-5c_2+22c_3=30$, resuelto por Jacobi hasta $\varepsilon_s=5\%$.

### Método de Gauss-Seidel
Es el método iterativo **más usado**. La diferencia clave con Jacobi: en cuanto se calcula un valor nuevo (p. ej. $x_1$), se usa **inmediatamente** en el cálculo de las siguientes incógnitas de la misma iteración (no se espera a la siguiente iteración completa como en Jacobi), lo que acelera la convergencia.

$$x_1 = \frac{b_1-a_{12}x_2-a_{13}x_3}{a_{11}} \qquad x_2 = \frac{b_2-a_{21}x_1-a_{23}x_3}{a_{22}} \qquad x_3 = \frac{b_3-a_{31}x_1-a_{32}x_2}{a_{33}}$$

Un punto de partida simple es suponer todas las $x$ iniciales en cero. El criterio de convergencia es análogo al de Jacobi:

$$\varepsilon_{a,i} = \left|\frac{x_i^{j}-x_i^{j-1}}{x_i^{j}}\right|\times100\% < \varepsilon_s \quad \text{para toda } i$$

### Jacobi vs. Gauss-Seidel

| Aspecto | Jacobi | Gauss-Seidel |
|---|---|---|
| Uso de valores nuevos | Solo hasta terminar la iteración completa | Inmediato, dentro de la misma iteración |
| Velocidad de convergencia | Más lenta | Más rápida (generalmente) |
| Facilidad de paralelizar | Alta (cada $x_i$ es independiente) | Baja (depende del orden secuencial) |
| Popularidad en la práctica | Menor | Es el método iterativo más usado |

### Aplicación práctica: leyes de Kirchhoff
Sistema resistivo usado como ejercicio: la ley de nodos ($\sum i = 0$) y la ley de mallas ($\sum \varepsilon - \sum iR = 0$) generan un sistema lineal de ecuaciones en las corrientes desconocidas de un circuito.

![[Metodos Numericos U2 Circuito Kirchhoff-20260824153817.png]]

---

## Unidad III: Interpolación

### Interpolación lineal y cuadrática
Dados $n+1$ puntos, existe un único polinomio de grado $n$ que pasa por todos ellos:

$$f(x) = a_0+a_1x+a_2x^2+\cdots+a_nx^n$$

**Interpolación lineal** (unir dos puntos con una recta), obtenida por triángulos semejantes:

$$f_1(x) = f(x_0) + \frac{f(x_1)-f(x_0)}{x_1-x_0}(x-x_0)$$

Cuanto menor el intervalo entre los puntos, mejor la aproximación (una curva se parece más a una recta en tramos cortos).

**Interpolación cuadrática**: con tres puntos se ajusta una parábola:

$$f_2(x) = b_0 + b_1(x-x_0) + b_2(x-x_0)(x-x_1)$$

con coeficientes:

$$b_0 = f(x_0) \qquad b_1 = \frac{f(x_1)-f(x_0)}{x_1-x_0} \qquad b_2 = \frac{\dfrac{f(x_2)-f(x_1)}{x_2-x_1}-\dfrac{f(x_1)-f(x_0)}{x_1-x_0}}{x_2-x_0}$$

![[Metodos Numericos U3 Interpolacion lineal vs cuadratica-20260824153958.png]]

*Ejemplo del curso: estimar $\ln 2$ interpolando entre $\ln 1=0$, $\ln 4=1.386294$ y $\ln 6=1.791759$ (valor verdadero $0.6931472$) — la estimación cuadrática mejora sobre la lineal, como se ve en la gráfica.*

### Polinomio de interpolación de Newton (diferencias divididas)
Generalización a grado $n$:

$$f_n(x) = b_0+b_1(x-x_0)+\cdots+b_n(x-x_0)(x-x_1)\cdots(x-x_{n-1})$$

Los coeficientes se calculan con **diferencias divididas finitas**, de forma recursiva:

$$f[x_i,x_j] = \frac{f(x_i)-f(x_j)}{x_i-x_j} \qquad f[x_i,x_j,x_k] = \frac{f[x_i,x_j]-f[x_j,x_k]}{x_i-x_k}$$

y así sucesivamente hasta $f[x_n,x_{n-1},\dots,x_0]$ (n-ésima diferencia dividida). El polinomio de Newton queda:

$$f_n(x) = f(x_0) + (x-x_0)f[x_1,x_0] + (x-x_0)(x-x_1)f[x_2,x_1,x_0] + \cdots$$

No requiere que los puntos estén igualmente espaciados ni ordenados. **Ventaja clave**: es recursivo, se pueden agregar puntos sin recalcular todo desde cero.

**Error de truncamiento** (análogo al residuo de Taylor), si se tiene un punto adicional $x_{n+1}$:

$$R_n \cong f[x_{n+1},x_n,\dots,x_0]\,(x-x_0)(x-x_1)\cdots(x-x_n)$$

### Interpolación de Lagrange
Reformulación del polinomio de Newton que **evita calcular diferencias divididas**:

$$f_n(x) = \sum_{i=0}^{n} L_i(x)\,f(x_i) \qquad \text{donde} \qquad L_i(x) = \prod_{\substack{j=0\\j\neq i}}^{n} \frac{x-x_j}{x_i-x_j}$$

Cada $L_i(x)$ vale 1 en $x=x_i$ y 0 en los demás puntos, de modo que la suma reproduce exactamente los datos. Versión lineal:

$$f_1(x) = \frac{x-x_1}{x_0-x_1}f(x_0) + \frac{x-x_0}{x_1-x_0}f(x_1)$$

Versión cuadrática:

$$f_2(x) = \frac{(x-x_1)(x-x_2)}{(x_0-x_1)(x_0-x_2)}f(x_0) + \frac{(x-x_0)(x-x_2)}{(x_1-x_0)(x_1-x_2)}f(x_1) + \frac{(x-x_0)(x-x_1)}{(x_2-x_0)(x_2-x_1)}f(x_2)$$

Newton vs. Lagrange: dan el **mismo polinomio único**, pero Newton facilita agregar puntos incrementalmente y estimar el error; Lagrange evita calcular diferencias divididas pero es menos cómodo si se quieren agregar puntos después.

### Estimación de parámetros por mínimos cuadrados
Cuando los datos tienen error experimental sustancial, interpolar exactamente es inapropiado — conviene **ajustar** una curva que no pase exactamente por los puntos.

**Regresión lineal**: modelo $y = a_0+a_1x+e$, con $e = y - a_0 - a_1x$ el residuo. De los criterios posibles para "mejor ajuste" (suma de errores, suma de valores absolutos, minimax), todos fallan salvo minimizar la **suma de los cuadrados de los residuos**:

$$S_r = \sum_{i=1}^n e_i^2 = \sum_{i=1}^n (y_i - a_0 - a_1x_i)^2$$

![[Metodos Numericos U3 Criterios ajuste minimos cuadrados-20260824153959.png]]

Derivando $S_r$ respecto a $a_0$ y $a_1$ e igualando a cero se obtienen las **ecuaciones normales**:

$$na_0 + \left(\sum x_i\right)a_1 = \sum y_i \qquad \left(\sum x_i\right)a_0 + \left(\sum x_i^2\right)a_1 = \sum x_iy_i$$

cuya solución es:

$$a_1 = \frac{n\sum x_iy_i - \sum x_i\sum y_i}{n\sum x_i^2-\left(\sum x_i\right)^2} \qquad a_0 = \bar y - a_1\bar x$$

**Tabla del Ejemplo 3.5 (ajuste lineal)** — nótese cómo $S_r$ (última columna) es mucho menor que $S_t=\sum(y_i-\bar y)^2$ (penúltima columna), señal de buen ajuste:

| $x_i$ | $y_i$ | $(y_i-\bar y)^2$ | $(y_i-a_0-a_1x_i)^2$ |
|---|---|---|---|
| 1 | 0.5 | 8.5765 | 0.1687 |
| 2 | 2.5 | 0.8622 | 0.5625 |
| 3 | 2.0 | 2.0408 | 0.3473 |
| 4 | 4.0 | 0.3265 | 0.3265 |
| 5 | 3.5 | 0.0051 | 0.5896 |
| 6 | 6.0 | 6.6122 | 0.7972 |
| 7 | 5.5 | 4.2908 | 0.1993 |
| **Σ** | **24.0** | **22.7143** | **2.9911** |

**Regresión polinomial** (grado $m$): $y = a_0+a_1x+a_2x^2+\cdots+a_mx^m+e$. Determinar sus coeficientes equivale a resolver un sistema de $m+1$ ecuaciones lineales simultáneas (ecuaciones normales). Para grado 2:

$$na_0+\sum x_ia_1+\sum x_i^2a_2=\sum y_i \\ \sum x_ia_0+\sum x_i^2a_1+\sum x_i^3a_2=\sum x_iy_i \\ \sum x_i^2a_0+\sum x_i^3a_1+\sum x_i^4a_2=\sum x_i^2y_i$$

**Bondad del ajuste** — error estándar y coeficiente de determinación:

$$S_{y/x} = \sqrt{\frac{S_r}{n-(m+1)}} \qquad r^2 = \frac{S_t-S_r}{S_t}$$

$r=r^2=1$ (ajuste perfecto, $S_r=0$); $r=r^2=0$ significa que el modelo no mejora nada respecto al promedio.

**Tabla del Ejemplo 3.6 (ajuste cuadrático)**:

| $x_i$ | $y_i$ | $(y_i-\bar y)^2$ | $(y_i-a_0-a_1x_i-a_2x_i^2)^2$ |
|---|---|---|---|
| 0 | 2.1 | 544.44 | 0.14332 |
| 1 | 7.7 | 314.47 | 1.00286 |
| 2 | 13.6 | 140.03 | 1.08158 |
| 3 | 27.2 | 3.12 | 0.80491 |
| 4 | 40.9 | 239.22 | 0.61951 |
| 5 | 61.1 | 1272.11 | 0.09439 |
| **Σ** | **152.6** | **2513.39** | **3.74657** |

---

## Unidad IV: Derivación e Integración Numéricas

> Nota: aunque el título de la unidad incluye "derivación", las diapositivas del curso solo desarrollan **integración numérica** (fórmulas de Newton-Cotes: trapecio y Simpson). No se encontró contenido de diferenciación numérica en el material.

### Introducción: fórmulas de Newton-Cotes
La idea central es reemplazar una función complicada (o datos tabulados) por un polinomio de aproximación fácil de integrar:

$$I = \int_a^b f(x)\,dx \approx \int_a^b f_n(x)\,dx$$

Existen formas **cerradas** (los datos en los límites de integración se conocen) y **abiertas** (los límites se extienden más allá de los datos; se usan para integrales impropias y ecuaciones diferenciales, no para integración definida).

### Regla del Trapecio
Es la primera fórmula cerrada de Newton-Cotes: usa un polinomio de **primer grado** (una recta) entre $a$ y $b$:

$$I = (b-a)\,\frac{f(a)+f(b)}{2}$$

Geométricamente es el área del trapecio bajo la recta que une $f(a)$ y $f(b)$: ancho × altura promedio.

**Error de truncamiento** (una sola aplicación): $E_t = -\dfrac{1}{12}f''(\xi)(b-a)^3$ — si $f$ es lineal, el error es cero; si tiene curvatura, hay error.

**Regla del trapecio de aplicación múltiple**: dividir $[a,b]$ en $n$ segmentos de ancho $h=(b-a)/n$ y sumar las áreas:

$$I = \frac{h}{2}\left[f(x_0) + 2\sum_{i=1}^{n-1}f(x_i) + f(x_n)\right]$$

Los puntos interiores reciben el doble de peso que los extremos (promedio ponderado).

![[Metodos Numericos U4 Regla trapecio aplicacion multiple-20260824153850.png]]

**Error de la regla múltiple**: $E_a = -\dfrac{(b-a)^3}{12n^2}\bar f''$ — al duplicar el número de segmentos, el error se divide entre 4.

### Regla de Simpson
Usar polinomios de mayor grado para unir los puntos da mejores estimaciones.

**Simpson 1/3**: ajusta una **parábola** (polinomio de Lagrange de 2º grado) a 3 puntos igualmente espaciados $x_0, x_1, x_2$ (con $h=(b-a)/2$):

$$I \cong \frac{h}{3}\left[f(x_0)+4f(x_1)+f(x_2)\right]$$

El punto medio se pondera por dos tercios, los extremos por un sexto. **Error** (una sola aplicación): $E_t = -\dfrac{(b-a)^5}{2880}f^{(4)}(\xi)$ — más exacta que el trapecio.

**Simpson 1/3 de aplicación múltiple** (requiere **número par** de segmentos):

$$I \cong (b-a)\,\frac{f(x_0) + 4\displaystyle\sum_{i=1,3,5,\dots}^{n-1}f(x_i) + 2\displaystyle\sum_{j=2,4,6,\dots}^{n-2}f(x_j) + f(x_n)}{3n}$$

Los puntos impares (términos medios de cada sub-parábola) llevan peso 4; los pares (compartidos entre parábolas adyacentes) llevan peso 2. **Error**: $E_a = -\dfrac{(b-a)^5}{180n^4}\bar f^{(4)}$.

**Simpson 3/8**: ajusta un polinomio de **3er grado** a 4 puntos ($h=(b-a)/3$):

$$I \cong \frac{3h}{8}\left[f(x_0)+3f(x_1)+3f(x_2)+f(x_3)\right]$$

Los puntos interiores pesan 3/8, los extremos 1/8. **Error**: $E_t = -\dfrac{(b-a)^5}{6480}f^{(4)}(\xi)$.

**¿Cuándo usar 3/8 en vez de 1/3?** Simpson 1/3 se prefiere normalmente (misma exactitud de 3er orden con menos puntos), pero 3/8 es útil cuando el número de **segmentos es impar**: se puede combinar Simpson 1/3 en los primeros segmentos (pares) y Simpson 3/8 en los últimos 3, manteniendo exactitud de tercer orden en todo el intervalo.

### Comparación de las fórmulas de integración

| Método | Grado del polinomio | Puntos requeridos | Segmentos | Error (1 aplicación) |
|---|---|---|---|---|
| Trapecio | 1 | 2 | Cualquiera | $O((b-a)^3 f'')$ |
| Simpson 1/3 | 2 | 3 | Par | $O((b-a)^5 f^{(4)})$ |
| Simpson 3/8 | 3 | 4 | Múltiplo de 3 | $O((b-a)^5 f^{(4)})$ |

---

## Notas de examen / puntos clave
- **Unidad I**: distinguir métodos **cerrados** (bisección, falsa posición — requieren $f(x_l)f(x_u)<0$, siempre convergen) de **abiertos** (Newton-Raphson, secante — más rápidos pero pueden divergir). El criterio de error sin conocer la raíz real es siempre $\varepsilon_a = |(x_r^{nueva}-x_r^{anterior})/x_r^{nueva}|\times100\%$.
- **Unidad II**: Gauss-Jordan es un método **directo** (número fijo de operaciones, sin sustitución hacia atrás porque normaliza a la identidad). Jacobi y Gauss-Seidel son **iterativos**; Gauss-Seidel converge más rápido porque usa los valores recién calculados dentro de la misma iteración.
- **Unidad III**: el polinomio de interpolación de grado $n$ que pasa por $n+1$ puntos es **único** — Newton (diferencias divididas) y Lagrange dan el mismo resultado por caminos distintos. Cuando los datos tienen ruido/error experimental, no se debe interpolar: se ajusta por **mínimos cuadrados** minimizando $S_r=\sum e_i^2$ (no la suma simple ni el criterio minimax, que no dan solución única).
- **Unidad IV**: recordar la fórmula general "$I \approx (b-a)\times \text{altura promedio}$" para las tres reglas de Newton-Cotes. Simpson 1/3 exige número **par** de segmentos; si el número de segmentos totales es impar, se combina con Simpson 3/8 en los últimos tres.
- En todas las reglas de integración: al aumentar el número de segmentos, el error disminuye con una potencia de $n$ (trapecio: $1/n^2$; Simpson: $1/n^4$) — Simpson converge mucho más rápido al refinar la partición.

## Páginas o fórmulas sin verificación visual completa
- Unidad I: los ejemplos numéricos resueltos (2.2, 2.3, 2.6, 2.8, etc.) se presentan en las diapositivas como **enunciados de ejercicio**, sin tablas de iteración visibles en el PDF (probablemente se resolvían en pizarrón/Excel en clase) — no se pudo capturar una tabla de convergencia real para bisección/Newton-Raphson/secante.
- Unidad II: no aparece factorización LU en el material (solo Cramer, eliminación/Gauss-Jordan, Jacobi y Gauss-Seidel) — se documentó únicamente lo que efectivamente cubre el curso.
- Unidad III: no aparecen splines (cúbicos ni de otro tipo) en las diapositivas, pese a ser tema común en otros cursos de interpolación — el material se detiene en Lagrange y mínimos cuadrados.
- Unidad IV: pese al título "Derivación e Integración Numéricas", el deck no incluye fórmulas de diferenciación numérica (diferencias hacia adelante/atrás/centradas); todo el contenido corresponde a integración (Newton-Cotes).
