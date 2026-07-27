
[[Estadistica Descriptiva]]

**Estadística:** Es la ciencia que se encarga de recopilar, clasificar, presentar y analizar un conjunto de datos.

**Estadística Descriptiva:** Es una presentación descriptiva de cualquier tipo de conjunto de datos.

Estadística Inferencial: Su punto de partida es una muestra que se generaliza la información estadística a una población. (**Estimaciones**)

**Variable:** Característica de interés de la población objetivo.

Dato: Valor que toma la variable.

**Clasificación de Variables:**
* <mark style="background: #BBFABBA6;">Por su tipo:</mark>
	* Variable <mark style="background: #FFB86CA6;">Cualitativa</mark>: Producen respuestas categóricas (**NO NÚMEROS**)
		* <mark style="background: #FFF3A3A6;">Variable Discreta</mark>

	* Variable <mark style="background: #FFB86CA6;">Cuantitativa</mark>: Producen respuestas numéricas (**SE EXPRESA EN NÚMEROS**)
		* <mark style="background: #FFF3A3A6;">Variable Discreta</mark>
		* <mark style="background: #FFF3A3A6;">Variable Continua</mark>

 * <mark style="background: #ABF7F7A6;">Por su densidad:</mark>
	 * Variable <mark style="background: #FFB86CA6;">Discreta</mark>: Surgen de un proceso de conteo (**ENTEROS**)
	 * Variable <mark style="background: #FFB86CA6;">Continua</mark>: Surgen de un proceso de medición (**DECIMAL O FLOAT**)

# **VARIABLES CUALITATIVAS**

<mark style="background: #ABF7F7A6;">Tabla Resumen</mark>
* **Frecuencia:** Es el numero de veces que aparece un mismo valor en una conjunto de datos

* **Frecuencia Relativa:** Es el cociente de la frecuencia entre el total de datos

```chart
type: pie
labels: [GRAFICA DE PASTEL]
series:
  - title: DATOS
    data: [1,2,3,4,5,6,7,8]
tension: 0.2
width: 45%
labelColors: true
fill: false
beginAtZero: false
bestFit: false
bestFitTitle: undefined
bestFitNumber: 0
```

```chart
type: bar
labels: [Lunes, Martes, Miercoles]
series:
  - title: Grafica de barras
    data: [1,3,4,5,6,7,8]
tension: 0.2
width: 80%
labelColors: false
fill: false
beginAtZero: true
bestFit: false
bestFitTitle: undefined
bestFitNumber: 0
```


## **VARIABLES CUANTITATIVAS** 

+ <mark style="background: #FFB86CA6;">Variabilidad:</mark> Diferencias en el comportamiento de un fenómeno observable que se repite bajo análogas condiciones debido a cambios en factores no controlables y que influyen sobre el.

+ <mark style="background: #ABF7F7A6;">Poblacion:</mark> Conjunto de individuales u objetos cuyas propiedades han de analizarse. **(N)**

+ <mark style="background: #BBFABBA6;">Parámetros:</mark> Características numéricas de una población. **($\mu,\sigma²$)**

+ <mark style="background: #FFB8EBA6;">Muestra:</mark> Es un subconjunto de una población cuyos resultados han de generalizarse para toda la población. **(n)**

+ <mark style="background: #FFF3A3A6;">Estadístico:</mark> Característica numérica de una muestra.

+ <mark style="background: #CACFD9A6;">Experimento Aleatorio:</mark> Procedimiento que bajo condiciones controladas permite obtener información sobre una o más variables y cuyas observaciones son impredecibles.


### **MEDIDAS DE TENDENCIA CENTRAL**

**a) MEDIA:** (Media Aritmética o Promedio): Se suman los valores de un conjunto y se divide entre el tamaño del conjunto. 
$$Media = \bar x$$

**b) MEDIANA:** Es el valor intermedio de un conjunto de datos ordenados (Ascendente o Descendente)
$$\mu = \frac{1}{N}*\Sigma{^n_{i=1}} \ *xi \qquad \tilde x= \frac{1}{N}*\Sigma{^n_{i=1}} \ *xi$$

**c) MODA:** Es el valor del dato que ocurre con mayor frecuencia.


#### **MEDIDAS DE VARIABILIDAD**

a) **RANGO:** Es la diferencia entre los valores mayor y menor de un conjunto de datos.
$$R=x(n)-x(1) \qquad \qquad \qquad \qquad *Datos \ ordenados$$

b) **Varianza:**  Es la desviación promedio de cada valor del conjunto de datos con respecto a la media al cuadrado y dividido entre n-1.
$$Inserte \ formula \ aqui$$

c) **DESVIACIÓN ESTÁNDAR:** Reduce a los mismas unidades de medición de los datos originales.
$$S=\sqrt{S\ ²} \qquad \quad S_{n-1}=\sqrt{S\ ²_{n-1}} \qquad \quad \sigma²=\frac{\Sigma{^N_{i=1}(x_{i-\mu})²}}{N}=S\ ²_n$$

d) **COEFICIENTE DE VARIACIÓN:** Es una medida independiente de las unidades de medición por lo que es la medida mas adecuada para comparar la variabilidad de la o mas conjuntos de datos. 
$$cv = \frac{S}{\bar x}*100 \%  $$

##### **DISPERSION DE LOS DATOS**

a) **PERCENTILES:** El i-esimo percentile es un valor tal que por lo menos un i (100%) de los elementos tienen dicho valor o menos, y un (100 - i)% de los elementos tienen este valor o más. 

* ***Pasos:**
	1) Ordenar los datos
	2) Calcular la posición:      $r= p(n-1) +1$ 
	3) Calcular el percentil
		* $Cp =(1-\triangle\hspace{-7pt}r) \ FALTA \ ACABAR \ FORMULA$
		* $\triangle\hspace{-7pt}r$    = parte decimal
		* $[r]$  = parte entera


###### **IDENTIFICADOR DE VALORES EXTREMOS**
````col
```col-md
flexGrow=1
===
**GRAFICA DE CAJA Y BRASOS:**
![[Puntos clave para estudiar-20240922180329106.png|240]]

```
```col-md
flexGrow=1
===
**Gráfica de puntos:**
![[Puntos clave para estudiar-20240922180509345.png|273]]

```
````

## TABLAS DE FRECUENCIA PARA VALORES CUANTITATIVOS

a) **CLASE:**  Es un intervalo de valores numéricos de una variable.

b) **RANGO:** Es la diferencia entre los valores mayor y menor de un conjunto de datos.
$$R=x(n)-x(1) \qquad \qquad \qquad \qquad *Datos \ ordenados$$
**Numero de clases:** 
$k =3.322 log_10(n)$
$n=numero \ de \ datos$ 

**Amplitud de clases:** $A=\dfrac{R}{k}$

**Histograma:** Representación gráfica de una distribución de frecuencia de frecuencia relativa o de porcentaje que se construye colocando los intervalos  de clase sobre un eje horizontal.  

**Ojiva:** Es una representación gráfica a partir de frecuencia acumulada, frecuencias relativas acumuladas o porcentaje acumulado a partir de las segmentadas.

**Probabilidad:**  Recuerde que un experimento aleatorio es un proceso de obtención de información que bajo análogas condiciones, no se puede predicar el resultado que se va a obtener.

La teoría de conjuntos aplicadas a la probabilidad tiene la siguiente terminología.

a) Al conjunto universo se le llama espacio muestral

b) A los subconjuntos se les llama eventos.

c) A los puntos en el conjunto se les llamara eventos simples, sucesos o elementos.

**Espacio Muestra:**  Es el conjunto de todos los resultados de una muestra o experimento aleatorio.

**Evento:** Cualquier subconjunto de un espacio muestral  
* ***Nota:** Se le llamara evento simple cuando el evento tenga un solo elemento, en caso contrario se le llama evento compuesto.

* Llamáremos evento seguro al que siempre se verifica (Espacio muestral) y se llamara evento imposible al que no se verifica numero (conjunto vació).

**Diagrama de Árbol:** Es una representación gráfica que permite visualizar un experimento en pasos multiples.

**Cardinalidad:** Es el numero de elementos de un evento o espacio muestral $(\#)$.

**Combinaciones:** Es una regla de conteo que proporciona el numero de combinación de $n$ obteniendo $r$ en $r$.
$\begin {pmatrix} n \\ r \end{pmatrix}= \dfrac{n!}{(n-r)! \quad r!}$

**Permutaciones:** El orden de selección es importante y el numero de resultados de $n$ objetos tomando de $r$ en $r$ son:
$P\begin {pmatrix} n \\ r \end{pmatrix}= \dfrac{n!}{(n-r)!}$

**Probabilidad:** Describe la posibilidad relativa de ocurrencia de algún evento. La probabilidad asignada a cada resultado experimental debe estar entre $0$ y $1$          $(0 \leq P(A) < 1)$

**Enfoques de probabilidad:** 
* **a) Enfoque clásico:** La asignación de probabilidad es apropiada cuando todos los resultados experimentales tienen la misma probabilidad. Sea $A$ un evento $P(A)=\dfrac{\#A}{\#S}$ 

* **b) Enfoque de la frecuencia relativa:** Es el mas conveniente cuando existen datos para estar la proporción de veces que se presentan los resultados de un experimento: $P(A)=\dfrac{fa}{n}$.

* **c) Enfoque subjetivo:** La asignación de probabilidad es el más indicada cuando no es factible el enfoque clásico o el de frecuencia relativa. La asignación es subjetiva y depende de la opinion del experto.

**Regularidad Estadística:** Si el estudio un fenómeno un numero grande de veces en condiciones constantes, las frecuencias relativas con la que ocurren diversos resultados, se establecen.

**Axioma de Kolmogorov:** En todo proceso probabilistico se debe cumpla los siguiente condiciones: 
1) $P(A) \geq 0$ 
2) $P(S)=1$   $\cdot$ Probabilidad total
3) Si $A_1,A_2,A_n$ son mutuamente excluyentes $P(UAi)$ = $P(Ai)$

Sean los eventos $A$ y $B$ entonces:
	1.- La probabilidad de que ambos eventos ocurran sera denotado por una interseccion. $P(A \cap B)$
	2.- La probabilidad que ocurran al menos un evento $A$ o $B$ estará por una union. $P(A \cup B)$

![[Pasted image 20241122221247.png|321]]

````col
```col-md
flexGrow=1
===
![[Pasted image 20241122221012.png|287]]
```
```col-md
flexGrow=1
===
![[Pasted image 20241122221125.png|254]]
```
````

**TEOREMA DE BAYES:**
![[Pasted image 20241122221355.png|546]]
En una planta de electronica se sabe que por experiencia pasada que la probabilidad es 0.84
$C_1$  : El trabajador de nuevo ingreso asiste al programa de capacitación $C$
$C_{2}$ : El trabajador de nuevo ingreso no asiste al programa de capacitación $C^C$

¿Cual es la probabilidad de que un nuevo trabajador cumplirá con la cuota de producción?
$0.7(0.84)+0.3(0.49)=0.735$

Si un trabajador cumplió con la cuota de producción ¿Cual es la probabilidad de que haya asistido al programa de capacitación?}
$$P(C_1|A)=\frac{P(C_1)P(A|C_1)}{\Sigma^2_{i=1}P(C_i)P(A|C_i)}=\frac{0.7(0.84)}{0.735}=0.8$$

