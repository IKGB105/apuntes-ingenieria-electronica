$\newcommand{\partialdiff}[2]{\dfrac{\partial{#1}}{\partial{#2}}}$
# 1-28 Definición y clasificación de las ecuaciones diferenciales
## Definición de ecuaciones diferenciales
Una ecuación que contiene derivadas de una o más variables independientes se dice que es una ecuación diferencial
## Clasificación de las ecuaciones diferenciales
Una primera clasificación de las ecuaciones diferenciales se hace atendiendo
* Orden
* Tipo 
* Linealidad

`col
col-md
flexGrow=1
===
### Orden 
El orden de una ecuación diferencial es el orden de la mayor derivada de la ecuación

```col-md
flexGrow=1
===
### Tipo
Si es una ecuación diferencial contiene derivadas de una o más variables dependientes respecto a una sola variable independiente, se dice que es una ecuación ordinaria

````

### Linealidad

Una ecuación diferencial se dice que es lineal si es de la forma
$$
a_n\dfrac{d^2y}{dx^2}+a_{n-1} (x) \dfrac{d^{n-1}y }{dx^{n-1}}+a_2(x)\dfrac{d^2x}{dx^2}+a_1(x)\dfrac{dy}{dx}+a_0(x)y=y(x)
$$
Esto significa que pasa por una ecuación diferencial sea lineal se requiere que
1. Todas las derivadas y las variables dependientes tengan  exponente cero o uno 
2. Los coeficientes de la ecuación son funciones de la variable independiente únicamente
3. La función g(x) es función de variables independientes

![[Pasted image 20250128111210.webp]]

# 1-29 Soluciones ED
Definición
Cualquier función $\phi$ definida en un intervalo I y que tiene al menos n derivadas continuas en I. las cuales cuando se sustituyen en una ecuación diferencial de n-esima orden, reducen a la ecuación a una identidad se dice que es una solución de la ecuación en el intervalo.

Una solución de una ed de n-ésimo orden es una función $\phi$ que posee al menos n derivadas para lo que 
$$
F(x,\phi,\phi',\dots,\phi^{(n)})=0 \ \forall x \in I
$$
Decimos que $\phi$ satisface la ed en I

### Intervalo de definición 
El intervalo  I en la definición anterior también se conoce como intervalo de definición, intervalo de validez, intervalo de existencia o dominio.
### Curva solución
La gráfica de una solución $\phi$ de una ed se llama curva solución

## Clasificación de la soluciones
La solución de una ed se clasifica en cuanto 
* la forma en que se representa a la función como trivial, explicita o implicita
* la cantidad de parámetros que tiene como uniparamétrica o uparamétrica
* si incluye o no a todas las soluciones como general o particular
* si no esta contenida en la familia n-parametrica como singular

A continuación definimos estos tipos de solución

### Solución Trivial
La solución de una ed que es igual a cero en un intervalo I se dice que es la solución trivial $\phi (x)=0$
### Solución explícita
Solución en la cual la variable dependiente se expresa solo en termino de la variable independiente y las constantes una solución explicita es una formula de la forma
$y=\phi(x)$
### Solución Implícita
La relación $g(x,y)=0$ es una solución en un intervalo I, si existe al enos una funcion $y=(x)$ que satisface la relación así como la ed.

### Familia de soluciones uniparamétricas
Una solución que contiene una constante arbitraria representa un conjunto $G(x,y,c)=0$  de soluciones llamado familia de soluciones uniparametricas.

### Familia de soluciones n-paramétricas
Cuando resolvemos una ed de orden n $F(x,y,y',y'',\dots,y^{(n)})=0$ buscamos una familia de soluciones n-paramétricas $G(x,y,c_1,c_2,\dots,c_n)=0$

> Nota: Una sola ed puede tener un número infinito de soluciones correspondientes a un número limitado de elecciones de los parametros

### Solución general
Si toda  solución de una edo de orden n $F(x,y,y',y'',y^{(n)})=0$ en un intervalo I se puede obtener a partir de una familia n-paramétrica $G(x,y,c_1,c_2,\dots,c_n)=0$ eligiendo apropiadamente los paramétricos $C_i, i=1,2,3,\dots,n$ entonces la familia es la solución general de la EDO.

### Solución particular
una solución de la ed que esté libre de la elección de paramétros se llama solución particular.

### Solución singular
Una solución que no se puede obtener usando un parametro especifico de la familia de soluciones se llama solución singular.
