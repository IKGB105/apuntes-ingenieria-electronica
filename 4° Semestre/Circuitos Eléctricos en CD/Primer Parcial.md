# Magnitudes Electricas y Unidades del (SI)
## 01-29-25

| Nombre                               | Definición                                       | Unidad          | Expresión Matematica                  |
| ------------------------------------ | ------------------------------------------------ | --------------- | ------------------------------------- |
| 1) Corriente Electrica (I)           | carga por unidad de tiempo                       | Amperes A       | $I=\dfrac{Q}{t}$                      |
| 2) Voltaje o Diferencia de Potencial | Energia por unidad de carga                      | Volts (V)       | $v=\dfrac{w}{q}$ w tiempo o trabajo J |
| 3) Resistencia electrica R           | Oposición de un material al paso de la corriente | Ohms $(\Omega)$ | $R=\dfrac{V}{I}$                      |
| 4) Potencia eléctrica (P)            | Tasa de transferencia de energía                 | Watts (W)       | $P=VI= I^2R=\dfrac{V^2}{R}$           |
| 5) Carga Electrica (C)               | Cantidad de electricidad portada por 1 circuito  | Coulumb (Q)     | $Q=I*t$                               |
| 6) Energia Electrica(W)              | Trabajo realizado por un sistema electrico       | Joules (J)      | $W= P*t$                              |

| Nombre                          | Unidades      | Simbolo                                   |
| ------------------------------- | ------------- | ----------------------------------------- |
| Capacitancia (C)                | Faradio (F)   | ![[Pasted image 20250129084651.png\|200]] |
| Inductancia (L)                 | Henrios ($H$) | ![[Pasted image 20250129084716.png\|200]] |
| Frecuencia (f)                  | Hertz (Hz)    |                                           |
| Conductividad (G)               | Siemens (S)   |                                           |
| Flujo magnetico ($\Phi$)        | Webers (Wb)   |                                           |
| Cantidad de flujo magnetico (B) | Tesla (T)     |                                           |

| Nombre                          | Simbolo                                   |
| ------------------------------- | ----------------------------------------- |
| Resistencia                     | ![[Pasted image 20250129084459.png\|300]] |
| Fuente de Voltaje               | ![[Pasted image 20250129084533.png\|300]] |
| Fuente de corriente             | ![[Pasted image 20250129084552.png\|300]] |
| Fuente dependiente de Voltaje   | ![[Pasted image 20250129084533.png\|300]] |
| Fuente dependiente de corriente | ![[Pasted image 20250129084552.png\|300]] |

# Elementos positivos 01-30-25

|                    |   Resistencia Electrica   |           Inductor           |                 Capacitor                 |
| :----------------: | :-----------------------: | :--------------------------: | :---------------------------------------: |
|     Se mide en     |         $\Omega$          |              H               |                     F                     |
|      Ecuacion      | $V = I*R$  Disipa energia | $Q=C*V$ Almacena Energia (V) | $V=L \dfrac{dI}{dT}$ Almacena energia (T) |
|       En CD        |   Se mantiene constante   |          Se bloquea          |        Se vuelve un corto circuito        |
| Respuesta a puesos |   Se mantiene constante   | Carga u descarga exponencial |            Crecimiento lineal             |

````col
```col-md
flexGrow=1
===

Carga y descarga capacitor
![[Pasted image 20250130082400.png|230]]

```
```col-md
flexGrow=1
===

Rizado de Señal
![[Pasted image 20250130083318.png]]

```
````

# Conexión Serie y Paralelo 01-30-25
![[Pasted image 20250130084731.png]]

# 01-31-25 Resistencia Equivalente 

**Resistencia en serie:** 
![[Pasted image 20250131081704.png]]

![[Pasted image 20250131081741.png]]


**Resistencias en paralelo:**
![[Pasted image 20250131081947.png]]

**Resistencias mixtas:** Se resuelve primero las paralelas y después se suman
![[Pasted image 20250131082157.png]]

# **Ley de Kirchhoff**

## Ley de Corrientes
"En un circuito en serie la corriente es igual para todos los componentes"$$i_f=i_1=i_2$$ "En un circuito en paralelo la corriente se divide en cada rama"$$i_f=i_1+i_2$$
![[Pasted image 20250131082729.png]]

![[Pasted image 20250131082853.png]]

## Ley de Voltajes

"En un circuito en serie la suma algebraica de las tensiones en cada elemento es igual al valor de la fuente "$$v_f=v_1+v_2$$ "En un circuito en paralelo la tension es la misma"$$v_f=v_1=v_2$$
![[Pasted image 20250131083040.png]]

![[Pasted image 20250131083106.png]]

# Elementos Activos

|                 | Fuente de Voltaje                                                                                                                                                                           | Fuentes de Corriente                                                                                                                                                                                                     |
| --------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ |
| Caso Ideal      | $V$ = Constante Resistencia interna = $0$ *Puede entregar cualquier cantiad de $I$ sin variar su $V$                                                                                        | I = constante R.interna = $\infty$  *Puede generar cualquier $V$ necesario para mantener su                                                                                                                              |
| Caso Real       | *Debido a la Rs, existe una caida en el $V$ cuando la "carga" demanda I. $V_{out}=V_{source}-I RS$ *1 bateria de 12V, con $Rs=0.1 \Omega$ con 1 carga $q'$  demanda 10 A. $V_{OUT}= 11 \ V$ | *La Rs es alto pero no $\infty$ *Se modela como $I_{OUT}=I_{SORUCE}-\dfrac{V_{OUT}}{Rs}$ *Se tiene 1 fuente de 1A, con $Rs=100k \Omega$ , si la carga genera una caida de 50 $V$ ¿Cual es la I real? $I_{OUT}= 0.9995 A$ |
| Fuentes Comunes | Baterias, Fuentes, Reguladores, Fuentes conmutadas                                                                                                                                          | Circuitos c/Transistores MOSFET, BJT, Fuentes con OPAMPs, Circuitos especializados LM317                                                                                                                                 |
| Aplicaciones    | Alimentación de circuitos digitales y micro controladores, Carga de baterias, Alimentación de equipo medico, Telecomunicaicones                                                             | Control de I en sistemas de iluminación, Polarización de transistores en circuitos analógicos, Control de motores en aplicaciones industriales.                                                                          |

# **Elementos Activos** 02/05/25

![[IMG_20250205_082821704_HDR.png]]

# **Divisor de  Voltaje** 02/06/25

![[Pasted image 20250206082633.png|813]]

### TAREA: 
**![](https://lh7-rt.googleusercontent.com/docsz/AD_4nXf-ff-XQGJc3Ng6xHXlXj6Xm6VVZY0c569t-7EeHlZ1zxLieypwoVEY_HFCTVQ1RWXQy8_KRHZTmIv4bUV_L11D60fQb4c4l-4XS_u3dBgjXcFOFfB5fI_GcrZlCQxW1ld-Z70CRg?key=D08LJDX2RE5PYP4vAjOOtQ7s)**
**Calcular la resistencia total:**
* $R_T=1000Ω+500Ω+220Ω+100Ω+33Ω$
* $R_T=1853Ω$

 **Calcular la corriente total:**
 * $I=\dfrac{V}{R_T}=\dfrac{15 V}{1853 \Omega} \approx 0.00810A$
 
 **Calcular los distintos voltajes:**
 *  $V_{\alpha \beta}=(0.00810 A)(1000 \Omega)=8.10 V$
 *  $V_{\beta \gamma}=(0.00810 A)(500 \Omega)=4.05 V$
 *  $V_{\gamma \delta}=(0.00810 A)(220 \Omega)=1.78 V$
 *  $V_{\delta \sigma}=(0.00810 A)(100 \Omega)=0.81 V$
 *  $V_{\sigma \varphi}=(0.00810 A)(1000 \Omega)=0.27 V$
 * $8.10+4.05+1.78+0.81+0.27=15 V$
# **Divisor de  Corriente** 02/07/25

Es un circuito que divide la corriente de una fuente entre 2 o más ramas paralelas.

Cada rama recibe una fraccion de la i total, proporcional a su conductancia [G] ó inversamente proporcional a su resistencia [R].

Se utilizan en sistemas de distribucion de energia y sistemas de proteccion electrica.

## Divisor de corriente Resistivo
![[Pasted image 20250207083043.png]]
* Encontramos $i_1$, $i_2$
	* $i_1=i_{total}(\dfrac{R2}{R1+R2})$
	* $i_1=10 \ A(\dfrac{3 \Omega}{2 \Omega + 3 \Omega})$
	* $i_2=10 \ A(\dfrac{2 \Omega}{2 \Omega + 3 \Omega})$

*Nota:* Perdidas térmicas y si agregas elementos en // la corriente se redistribuye,

## Divisor de corriente capacitivo
![[Pasted image 20250207083119.png]]

## Divisor de corriente inductivo
![[Pasted image 20250207083127.png]]


## Divisor de Corriente de N Elementos

Obtenemos la R equivalente:
* $\dfrac{1}{Req}=\dfrac{1}{R1}+\dfrac{1}{R2}+\dfrac{1}{R3}$
* $\dfrac{1}{Req}=\dfrac{1}{2 \Omega}+\dfrac{1}{4 \Omega}+\dfrac{1}{6 \Omega}$
* $\dfrac{1}{Req}=0.9166$
* $Req=1.09 \Omega$

Para obtener la corriente:
* $i_k=i_{total}(\dfrac{Req}{Rk})$
* $i_1=20 \ A(\dfrac{1.09 \Omega}{2 \Omega})=10.9 A$
* $i_2=20 \ A(\dfrac{1.09 \Omega}{4 \Omega})=5.45 A$
* $i_3=20 \ A(\dfrac{1.09 \Omega}{6 \Omega})=3.6 A$
* $i_{total} \approx 20 A$

## Ejercicio: 
![[Pasted image 20250207084944.png]]

* $\dfrac{1}{Req}=\dfrac{1}{R1}+\dfrac{1}{R2}+\dfrac{1}{R3}$
* $\dfrac{1}{Req}=\dfrac{1}{100 \Omega}+\dfrac{1}{220 \Omega}+\dfrac{1}{330 \Omega}+\dfrac{1}{470 \Omega}+\dfrac{1}{530 \Omega}$
* * $\dfrac{1}{Req}=0.02159$
* $Req=46.317 \Omega$

* $i_k=i_{total}(\dfrac{Req}{Rk})$
* $i_1=15 \ A(\dfrac{46.317 \Omega}{100 \Omega})=6.94755 A$
* $i_2=15 \ A(\dfrac{46.317 \Omega}{220 \Omega})=3.1579 A$
* $i_3=15 \ A(\dfrac{46.317 \Omega}{330 \Omega})=2.1053 A$
* $i_2=15 \ A(\dfrac{46.317 \Omega}{470 \Omega})=1.478 A$
* $i_3=15 \ A(\dfrac{46.317 \Omega}{530 \Omega})=1.31085 A$
* $i_{total} \approx 6.94755+3.15579+2.1053+1.478+1.31085=15 A$
