3.1 Variables Aleatorias
3.2 Distribuciones
3.3 Bi-variables  (2 Variables)
*Nota:* Para la determinación de probabilidades estarán a partir de intervalos. 
Para calcular la probabilidad sera a partir de determinar el area bajo la curva.
$\newcommand{\fpartes}[2]{\left\{\begin{aligned}{#1}\\{#2}\end{aligned}\right.}$
**Funciones**     
````col
```col-md
flexGrow=1
===
$y=2+3x$
![[Distribuciones para variables continuas-20241028072508410.png]]
```
```col-md
flexGrow=1
===
$y=x²+x$
![[Distribuciones para variables continuas-20241028072557457.png]]
```
````

*Integrar la siguiente función:*
1. $f(x)=\dfrac{x}{2}$:
$\int_{0}^{2}\int{\dfrac{x}{2}dx}=\dfrac{1}{2} \int_{0}^{2}{x \ dx}=(\dfrac{1}{2})(\dfrac{x²}{2})+C=|_{0}^{2} \dfrac{x²}{4}=\dfrac{2²}{4}- \dfrac{0²}{4}=1$

2. $f(x)=\dfrac{x²}{2}$:
$\int_{0}^{2}\int{\dfrac{x²}{2}dx}=\dfrac{1}{2} \int_{0}^{2}{x² \ dx}=(\dfrac{1}{2})(\dfrac{x³}{3})+C=|_{0}^{2} \dfrac{x³}{6}=\dfrac{x³}{6}- \dfrac{0²}{4}=\dfrac{8}{6}=\dfrac{4}{3}$

3. $f(x)=\dfrac{x³}{2}$:
$\int_{0}^{2}\int{\dfrac{x³}{2}dx}=\dfrac{1}{2} \int_{0}^{2}{x³ \ dx}=(\dfrac{1}{2})(\dfrac{x⁴}{4})+C=|_{0}^{2} \dfrac{x^4}{8}=\dfrac{x⁴}{8}- \dfrac{0⁴}{8}=\dfrac{16}{8}$

Recuerde que una variable aleatoria es una función que transforma un espacio muestral de un experimento aleatorio en un conjunto de numero reales.

Para variables continuas consideramos todos los valores posibles en un intervalo donde el dominio y contra dominio son números reales.

---
## Función de Densidad de probabilidad
````col
```col-md
flexGrow=1
===
Describe como se distribuyen las probabilidades en un intervalo de valores de la variable aleatoria continua. 

Condiciones:
1. $f(x) \geq 0$ 
2. $\int_{-\infty}^{\infty}f(x)=1$ 

Intervalo seria de $-\infty < x < \infty$
```
```col-md
flexGrow=1
===
![[Pasted image 20241028074950.png]]
```
````
---
## Función de distribución acumulada 

Es la probabilidad de que $X$ sea menor o igual a un valor especifico:
$F^{(x)}: \mathbb{R} \to [0,1]$
$x: F^{(x)}= P(X \ge x)$
$$F^{(x)} = \int \limits_{-\infty}^{\infty} f_X^{(t)} d(t)$$
$$
P(a \le x \le b) = \int \limits_{a}^{b} f(x)dx

$$
$$
P(X=a) = \int \limits_{a}^{a} f(x) dx=0
$$

**Valor Esperado:**
Es una medida de localización central y esta definido por:
$$\mu=E[X]=\int_{- \infty}^{\infty}x \ f_x(x) \ dx$$

**Varianza:**
La varianza es una medida de dispersion o variabilidad en los *valores de la variable aleatoria*: 
$$\sigma²=V[X]=\int^{\infty}_{-\infty}(x-\mu)² \ f_{x}(x) \ dx$$

*Nota:* Para variables continuas es mas fácil trabajar con los momentos.
$$V[X]=\sigma²=E[X²]-(E[X])²$$
$$E[X²]=\int^{\infty}_{\infty} x² \ f_x(x)\ dx$$

**Desviación estándar**
Recuérdese obtener la desviación estándar para medir la dispersion de los valores de X en términos de las mismas unidades de medición
$$\sigma =\sqrt{\sigma²}=\sqrt{V[X]}$$

**Ejemplo:** Sea $Y$ una variable aleatoria continua con $fdp$
$f_Y(y)=\dfrac{1}{8}(y+1)$    $2<y<4$

a) Verificar que es una $fdp$
$\int^{4}_{2} \dfrac{1}{8}y+1 \ dy=\dfrac{1}{8}\int^{4}_{2}y+1 \ dy=\dfrac{1}{8} \int^{4}_{2}y+1=\dfrac{1}{8} [\dfrac{y²}{2}+y|_{2}^{4}]$
$=\dfrac{1}{8}[\dfrac{4²}{2}+4-\dfrac{2²}{2}+2]=\dfrac{1}{8}(8+4)-(2+2)=1$

````col
```col-md
flexGrow=1
===
b) Representar gráficamente
$f_Y(y)=\dfrac{1}{8}(y+1)$    $2<y<4$
![[Distribuciones para variables continuas-20241030075349284.png|295]]
```
```col-md
flexGrow=1
===

```
````
c) Valor esperado
$$\mu=E[X]=\int_{- \infty}^{\infty}x \ f_x(x) \ dx$$

d) Varianza
$$\sigma²=V[X]=\int^{\infty}_{-\infty}(x-\mu)² \ f_{x}(x) \ dx$$

e) Desviación Estándar
$$\sigma =\sqrt{\sigma²}=\sqrt{V[X]}$$

f) $fda$ 
$F^{(y)}=\dfrac{1}{8}\int^{y}_{2}(t+1)dt=\dfrac{1}{8}[\dfrac{t²}{2}+t]|_{2}^{y}$
$$[\dfrac{1}{8}[\dfrac{y²}{2}+y]-[\dfrac{1}{8}[\dfrac{2²}{2}+2]]]=\dfrac{y²}{16}+\dfrac{y}{8}-\dfrac{1}{2}$$
![[Distribuciones para variables continuas-20241101072512048.png]]

g) Calcular las siguientes probabilidad
1. $P(y \leq 2.5)$
$\int^{2.5}_{2}f(y)dy=\dfrac{2.5²}{16}+\dfrac{2.5}{8}-0.5=0.203125$

2. $P(y > 3)$
$\int^{3}_{2}f(y)dy=\dfrac{3²}{16}+\dfrac{3}{8}-0.5=1-0.4375= 0.5625$

3. $P(2.7<y <3.5)$
$\int^{3.5}_{2}f(y)dy=\dfrac{3.5²}{16}+\dfrac{3.5}{8}-0.5=0.703125$
$\int^{2.7}_{2}f(y)dy=\dfrac{2.7²}{16}+\dfrac{2.7}{8}-0.5=0.455625+0.3375-0.5= 0.293125$

$0.703125-0.293125= 0.41$

**TAREA PARA EL LUNES:**
![[Distribuciones para variables continuas-20241102170331916.png]]

$fda$
$F_x^{(x)}=P(X \leq x)=\int^{x}_{-\infty}f_X(t)dt$
# Modelos de probabilidad

**Distribución Uniforme:** Sea $x$ una variable aleatoria continua con $fdp$ con distribución uniforme si:
$$f_x(x)=\left\{\begin{aligned}& \dfrac{1}{b-a} \quad a \leq x \leq b \\& 0 \quad\qquad \text{de otro modo}\end{aligned}\right.$$

*Objetivo:* Obtener la probabilidad de que X tome un valor en el intervalo $[𝑎', 𝑏']$ , es decir, el área bajo la gráfica de la función de densidad.

*Nota:* La distribución uniforme es simétrica, no tiene moda y su mediana es igual a la media.

La distribución acumulada es:
$$F_X(x)=\left\{\begin{aligned}& \ 0  \quad \qquad x < a\\& \dfrac{x-a}{b-a} \quad a \leq x \leq b \\& 1 \quad\qquad x > b\end{aligned}\right.$$

---

**Distribución Normal:** Sea $X$ una variable aleatoria continua con $fdp$ normal si:
$$f_x(x)=\left\{\begin{aligned}& \dfrac{1}{\sqrt{2 \pi \sigma²}}e^{[-\dfrac{1}{2\sigma²}(x-\mu)²]} \quad - \infty \leq x \leq \infty \\& 0 \hspace{5cm} \text{de otro modo}\end{aligned}\right.$$

*Objetivo:* Obtener la probabilidad de que X tome un valor en el intervalo $[𝑎, 𝑏]$ , es decir, el área bajo la gráfica de la función de densidad.

El modelo de probabilidad sera util para realizar estimaciones.

Propiedades 

*Asíntotas:* La curva normal es asintótica al eje de abscisas (horizontal). (Cualquier valor entre −∞ y ∞ es teóricamente posible). 

*Simetría:* Respecto a su media 𝜇, en la recta 𝑥 = 𝜇. La media, la moda y la mediana son iguales. Monotonía: creciente (−∞, 𝜇) y decreciente (𝜇, +∞) 

*Signo:* Siempre positiva. Forma: Depende de los parámetros 𝜇 y 𝜎. 

*Nota:* Cuanto mayor sea el valor de 𝜎 , más se dispersarán los datos en respecto a la media y la curva será más plana

Características: 
* No depende de ningún parámetro. 
* Su media es 0 y varianza 1, es simétrica. 
* Los puntos de inflexión en Z=-1 y Z=1

![[Pasted image 20241106071916-1.png]]
**EJEMPLO 19 PAGINA 242 (Diapositiva 20 de distribución Uniforme normal**

Ejercicio #2 11/11/2024
Suponga que en promedio se adquieren 100 cilindros semanalmente y que el 90% de las veces la demanda semanal esta por debajo de 115.

a) Calcular la desviación estándar $\sigma$
b) Calcular la probabilidad de que se adquieran menos de 93 cilindros
c) Percentil 30  / Decil 3

$$z=\dfrac{x-\mu}{\sigma}$$

a) $\dfrac{x-\mu}{z}=\sigma$ $= \dfrac{115-100}{1.285}=11.77$

b) P(X)= $z=\dfrac{x-\mu}{\sigma}$ $= \dfrac{93-100}{11.77}=-0.597$  —> 0.275 en z

c) $-0.525 = \dfrac{x-100}{11.77}=(-0.525*11.77)+100= 93.82075$

---
**Distribución Exponencial** 
Sea X una variable aleatoria continua con una función de densidad de probabilidad f(x), tendrá distribución Exponencial si:
$f(x) = \begin{cases} \lambda e^{-\lambda x} & \text{si } x \geq 0 \\ 0 & \text{de otro modo} \end{cases}$

*Objetivo:* Calcular la probabilidad para un intervalo $[𝑎, 𝑏 ]$para el primer éxito

*Consideraciones:*
$f_X(x) \geq 0$

$f_X(x) = \lim_{x \to \infty} \lambda e^{-\lambda x} = 0$

$f_X(x) = \lim_{x \to 0} \lambda e^{-\lambda x} = \lambda$

Valor esperado $E[X]$
$$\dfrac{1}{\lambda}$$

Varianza $\sigma²$ 
$$\dfrac{1}{\lambda²}$$

*x = Tiempo para el primer éxito*
Suponga que se reciben en promedio 2 llamadas por minuto en una caseta telefónica.
a) ¿Cuál es la probabilidad de que la siguiente llamada llegue en 5 minutos? 
$P(X \leq 5)$
$F^{(5)}=1-e^{-2(5)}=1-e^{-10}=0.9999999$

b) ¿Cuál es la probabilidad de que la siguiente llamada llegue entre 2 y 6 minutos?
$F^{(6)}=1-e^{-2(6)}=1-e^{-12}=0.9999938557876467$
$F^{(2)}=1-e^{-2(2)}=1-e^{-4}=0.9816843611112658$
$0.9999938557876467-0.9816843611112658= 0.0183094946763809$

c) Suponga que la recepcionista tiene que salir durante 1 minuto. ¿Cuál es la probabilidad de que ninguna durante su ausencia? 
$F^{(1)}=1-e^{-2(1)}=1-e^{-2}=0.8647$

d) Calcular el valor esperado y varianza.
$\mu = E[X]=\dfrac{1}{2}=0.5 \ minutos$
$\sigma ²=V[X]=\dfrac{1}{2²}=0.25$
$\sigma =0.5 \ minuto$

---
Sea x una variable aleatoria continua con fdp gamma
$$\fpartes{\dfrac{\lambda^{\beta}}{\Gamma (\beta)} x^{\beta-1} e^{-\lambda x} \qquad x \ge 0, \beta > 0, \lambda >0}{0 \qquad d.o.m}$$

Objetivo: Obtener la probabilidad de que x toe un valor en el intervalo [a,b] es decir, el área bajo la gráfica de la función de densidad, para el entre el tiempo cero y el instante en que sucede el 𝛽 –ésimo evento

Si $\beta=1$ la  distribucion es la exponencial
$\mu=E[x]= \dfrac{\beta}{\lambda}$         $\sigma^2=V[X]=\dfrac{\beta}{\lambda^2}$
Dado que la distribucion gama no contaos con una funcion amigable utilizamos la siguiente funcion de distribucion acumulada

#formularioPYE
$$F_X{(x)}=1-\sum\limits_{j=0}^{\beta-1}\dfrac{e^{-\lambda x }(\lambda x)^j}{j!}$$
## Ejercicio
Suponga que una pieza metálica se romperá después de sufrir 2 ciclos de esfuerzo. Si estos ciclos ocurren de manera independiente a una frecuencia de 2 por cada 100 horas. 
x: tiempo p el segundo exito
$\lambda \mapsto$ Intervalo
2    100
1       50
$\lambda=2/100=0.02$
$\beta =2$ 2do exito

a) ¿Cuál es la probabilidad de que ocurra el segundo ciclo en un intervalo de tiempo de por lo menos 150 horas? 
	$P(X>150)=1-F(150)=1-\left(1-\sum\limits_{j=0}^{2-1}\dfrac{e^{-(0.02) (150) }((0.02)(150))^j}{j!}\right)$
$1-(1-0.199)= 0.199$

b) ¿Cuál es la probabilidad de que ocurra el tercer ciclo en un intervalo de tiempo de entre 180 y 250 horas? 
$P(180<X<250)$
![[Pasted image 20241119072019.png|321]]
c) ¿Cuál es la probabilidad de que el siguiente ciclo de esfuerzo llegue entre 50 y 110 horas? 
![[Pasted image 20241119072100.png]]
d) Calcular el valor esperado y varianza del tiempo para el segundo ciclo.
![[Pasted image 20241119072111.png]]

Modelo:

---
**Distribución Weibull**
Sea $X$ una variable aleatoria continua es continua si:
$$f_X(x)= \fpartes{\beta \alpha^{\beta}x^{\beta-1}e^{-(ax)^{\beta}} }{0 \qquad \text{de otro modo}}$$

Objetivo: Determinar la probabilidad de un intervalo de valores de $X$

$$\mu = E[X]=\dfrac{1}{a}\ \Gamma \ (1+\dfrac{1}{\beta})$$

$$\sigma²=V[X]=\dfrac{1}{a²}[\ \Gamma \ (1+\dfrac{2}{\beta})\ -\ [\Gamma(1+\dfrac{1}{\beta})]²]$$
***NOTA*** Tienen que ser enteros:
            ![[Pasted image 20241120073354.png]]

Distribución acumulada
$$F_X(x)=1-e^{-(ax)^\beta}$$



**Ejercicios complementarios.**

1.- En ciertos experimentos, el error que se comete al determinar la densidad de una sustancia es una variable aleatoria que tiene densidad uniforme con parámetros y .

1. ¿Cuál es la probabilidad de que el error se encuentre entre 0.001 y 0.002?

$F_x(0.001)=\dfrac{0.001-(-0.015)}{0.015-(-0.015)}=\dfrac{0.016}{0.03}=0.533$
$F_x(0.002)=\dfrac{0.002-(-0.015)}{0.015-(-0.015)}=\dfrac{0.015}{0.03}=0.5666$
$P(0.001 \leq x \leq 0.002)=F_x(0.002)-F_x(0.001)=0.0333$


2. ¿Cuál es la probabilidad de que el error exceda 0.005?
    
$P(x > 0.005)=F_x(0.005)=\dfrac{0.005-(-0.015)}{0.005-(-0.015)}=(0.666)^C=1-0.666=0.3333$

3. Encuentre la media y la desviación estándar del error.
    
$E[X]=\dfrac{a+b}{2}=\dfrac{-0.015+0.015}{2}=\dfrac{0}{2}=0$

$V[X]=\dfrac{(b-a)²}{12}=\dfrac{[(0.015)-(-0.015)]²}{12}=\dfrac{0.0009}{12}=0.000075$

$\sigma=\sqrt{0.000075}=8.66x10^{-3}$

4. Encuentre el valor por debajo del cual se halla el 25% de los valores de la distribución.

$P(x)=25\%$     $25\%=\dfrac{x-a}{b-a}$    $25\%(b-a)+a=25(0.03)-(0.015)=-0.0075$ 


2.- Suponga que la cantidad de café instantáneo colocada por una máquina llenadora en vasos de 170 ml es una variable aleatoria con una distribución normal con una desviación estándar de 1.5 ml. Si sólo el 3% de los vasos van a contener menos de 170 ml de café:

1. Encuentre la media del contenido en estos frascos
    
$Z=\dfrac{x-\mu}{\sigma} -> -1.88=\dfrac{170-\mu}{1.5} -> -1.88*1.5=170-\mu -> 1.88*1.5+170=\mu   -> 172.82$

2. Encuentre el valor por debajo del cual se halla el 25% de los valores de la distribución.


6.- Considere que la resistencia final a la tensión (ksi) a -128.8 °C de un tipo de acero que presenta fragilidad en frío a bajas temperaturas, tiene una distribución Weibull con parámetros de tasa y parámetro de forma . $\alpha =\dfrac{1}{100}$    $\beta =20$

$$F_X(X)=1-e^{-(\alpha x)^\beta}=$$

1. ¿Cuál es la probabilidad de que la resistencia final a la tensión este entre 95 y 101 ksi?
$$1-e^{-(0.01 * 101)^{20}}-1-(e^{-(0.01 *95)^{20}})=0.70-0.30= 0.40$$

2. ¿Cuál es la probabilidad de que la resistencia final a la tensión sea menor a 105 ksi?
    $$F_X(X)=1-e^{-(\alpha x)^\beta}=F_X(X)=1-e^{-(0.01 * 105)^{20}}=0.92$$
3. Calcular el valor esperado y desviación estándar de la resistencia final a la tensión.
$$\dfrac{1}{a}\ \Gamma \ (1+\dfrac{1}{\beta})$$

$$\dfrac{1}{0.001}*\Gamma(1+\dfrac{1}{20})=\dfrac{1}{0.001}*\Gamma(1.05)=\dfrac{1}{0.001}*0.974=974$$
$$\dfrac{1}{a²}[\ \Gamma \ (1+\dfrac{2}{\beta})\ -\ [\Gamma(1+\dfrac{1}{\beta})]²]$$
$$\dfrac{1}{0.001²}[\ \Gamma \ (1+\dfrac{2}{20})\ -\ [\Gamma(1+\dfrac{1}{20})]²]= 1 \times10⁶( \Gamma \ (\dfrac{21}{20})\ -\ [\Gamma(\dfrac{21}{20})]²)=$$

$$1 \times10⁶[(0.974)-[0.974]²]=1 \times 10⁶ *.025324=25324$$