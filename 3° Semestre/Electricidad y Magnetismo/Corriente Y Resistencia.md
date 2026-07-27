**Corriente Eléctrica:**
````col
```col-md
flexGrow=1
===
Se puede decir que la *corriente eléctrica* $(i \ o \ I)$ en algún material o sustancia es el flujo neto de carga eléctrica en alguna determinada dirección, diferente de cero. Este flujo de carga eléctrica depende del material por el cual circula la carga eléctrica y de la diferencia de potencial aplicada al material. 

En la figura se muestran portadores de carga positiva $(q)$ moviéndose a la derecha y que atraviesan un area $A$. Sea $\Delta q$ la cantidad de carga eléctrica que atraviesa el area $A$ en el intervalo de tiempo $\Delta t$, entonces definimos a la corriente eléctrica promedio $\overline{i}$ como el cociente entre $\Delta q$ y $\Delta t$m entonces: 
```
```col-md
flexGrow=1
===
‎ 
‎    
‎    
![[Corriente Y Resistencia-20241030132151275.png]]
```
````
#FORMULA
$$\overline{i}=\dfrac{\Delta q}{\varDelta{t}}$$

Si hacemos que el intervalo de tiempo $\Delta t$ sea mucho muy pequeño, entonces podemos definir a la *corriente eléctrica instantánea $(i)$* como: 
#FORMULA 
$$i=\lim_{\varDelta{t} \to 0}\dfrac{\Delta q}{\Delta t}=\dfrac{dq}{dt}$$

#FORMULA
$$i=\dfrac{dq}{dt}$$

Las unidades de la corriente eléctrica son los amperes:
$$1 \dfrac{C}{s}=1 A(amp)$$ 
Los portadores de carga que se cruzan la superficie de area $A$ pueden ser positivos, negativos o ambos.

Es una regla convencional asignar a la corriente la misma dirección que la del flujo de carga positivo. 

En los conductores eléctricos, la corriente esta ocasionada por el movimiento de electrones, por lo tanto, en cualquier conductor, la dirección de la corriente es la opuesta a la dirección del flujo de los electrones. 

En un acelerador de partículas la corriente puede estar en la misma dirección en la que se mueve la carga positiva. En otros casos en los que se involucran gases y electrolitos, la corriente es el resultado del flujo tanto de carga positiva como de cargas negativa.

Si conectamos un tramo de alambre a los cables de prueba de un multímetro su lectura sera de cero, lo cual implica que el campo eléctrico en todo el conductor es cero. 

Cuando se conectan los extremos de un alambre a una pila o batería, se establece en el interior del alambre un campo eléctrico diferente de cero, por lo cual se ejerce una fuerza sobre los portadores de carga que hace que se muevan preferencialmente en una dirección, estableciéndose un flujo neto de carga eléctrica diferente de cero, es decir una corriente eléctrica en el interior del alambre.

**Modelo microscópico de la corriente:**
````col
```col-md
flexGrow=1
===
Considere la corriente en un conductor de area de seccion transversal $A$, el volumen de una seccion del conductor de longitud $\varDelta{x}$ es $A \Delta x$. 

Si $n$ representa el numero de portadores de carga moviles por la unidad de volumen, el total de los portadores de carga en la region es $nA \Delta x$, por lo tanto, la carga total $\Delta q$ en esta seccion es: $\Delta q=(nA \Delta x) q$  donde $q$ es la carga de cada portador. 
```
```col-md
flexGrow=1
===
![[Corriente Y Resistencia-20241030134321960.png]]
```
````

Si los portadores se mueven con una rapidez $v_d$, el desplazamiento que experimentan en la dirección $x$ en el intervalo de tiempo $\Delta t$ es el intervalo de tiempo requerido para que todos los portadores de carga del cilindro atraviesan la sección transversal de area $A$, entonces:
$\Delta q=(nAv_d \Delta t)q$  dividiendo la ecuación entre $\Delta t$, obtenemos: 

$\dfrac{q}{t}=\dfrac{(nAv_d \Delta t)q}{\Delta t}=nAqv_d$

Recordando la definición de corriente promedio, podemos escribir:
- [ ] #FORMULA Corriente Promedio
$$\overline{i}=nAqv_d$$

La rapidez de los portadores de carga $v_d$ es una rapidez promedio que se conoce como *rapidez de arrastre*.

![[Corriente Y Resistencia-20241030135515123.png]]
a) Diferencia de potencial aplicado al conductor es cero.

b) Diferencia de potencial aplicado al conductor diferente de cero.

Movimiento en zigzag. Cuando se aplica una diferencia de potencial a un conductor se establece un campo eléctrico en el interior del conductor; este campo ejerce una fuerza eléctrica sobre los electrones lo que produce un desplazamiento promedio a una rapidez $v_d$ a lo largo del conductor.

# Ley de Ohm y Resistencia 

Considere un conductor de area $A$ que transporta una corriente $i$. Se define a la *densidad de corriente* ($\vec{j}$) en el conductor como la corriente por unidad de area, es decir:
- [ ] #FORMULA Densidad de corriente
$$|\vec{j}|=\dfrac{i}{A}  \qquad \qquad \dfrac{Ampere}{metro²}$$

Su dirección es en la que circula la corriente eléctrica (dirección en  la que se mueven los portadores de carga positivos).

Dado que la corriente $i=nqv_dA$, entonces: 
- [ ] #FORMULA Densidad de corriente
$$j=\dfrac{nqv_dA}{A}=nqv_d \qquad \qquad \qquad Unidades: \dfrac{A}{m²}$$

Tan pronto se mantiene una diferencia de potencial a través del conductor se establece una densidad de corriente y un campo eléctrico. En algunos materiales, al densidad de corriente es directamente proporcional al campo eléctrico.
- [ ] #FORMULA
$$J=\sigma E$$

Donde la constante de proporcionalidad $\sigma$ se conoce como *conductividad* del conductor. A los materiales que cumplen con la ecuación anterior siguen la ley de Ohm.

La *Ley de Ohm* afirma que: para muchos materiales(incluyendo la mayor parte de los metales) la razón de la densidad de corriente al campo eléctrico es constante $\sigma$ que es independiente del campo eléctrico que produce la corriente.

Los materiales y dispositivos que obedecen la ley de Ohm se conocen como materiales *ohmicos*.

Considere un segmento de alambre recto de area de sección transversal uniforme $A$ y longitud $l$, como se muestra en la figura.

De un extremo al otro del alambre se mantiene una diferencia de potencial $\varDelta{V}=V_b-V_a$, lo que genera en el alambre un campo eléctrico y una corriente. 
````col
```col-md
flexGrow=1
===
Si suponemos que el campo eléctrico es uniforme, la magnitud de la diferencia de potencial a través del alambre esta relacionado con el campo eléctrico dentro del alambre mediante la ecuación $\Delta V=E \ l$, sustituyendo en la definición de la magnitud de la densidad de corriente, obtenemos: $j=\sigma \dfrac{\Delta V}{l}$   →    $\Delta V =\dfrac{j \ l}{\sigma}$ 
```
```col-md
flexGrow=1
===
![[Corriente Y Resistencia-20241101123437525.png|334]]
```
````
Pero $j=i/A$, luego: $\Delta V=\dfrac{l}{\sigma}(\dfrac{i}{A})=(\dfrac{l}{\sigma \ A})i$

A la cantidad entre paréntesis se le llama *resistencia eléctrica (R)* del conductor, Luego
- [ ] #FORMULA Resistencia Eléctrica
$$R=\dfrac{l}{\sigma A} \qquad \qquad 1 \Omega=1\dfrac{V}{A}$$

Entonces :
- [ ] #FORMULA 
$$\Delta V=R \ i$$

La mayoría de los circuitos eléctricos usan elementos llamados resistores para controlar la corriente en las diferentes partes del circuito. Hay dos tipos comunes de resistencias, las resistencias de material aglomerado, que contiene carbono y la resistencia bobinada, que consiste en una bobina de alambre. 

El reciproco de la conductividad es la *resistividad* $\rho$ :
- [ ] #FORMULA Resistividad
$$\rho=\dfrac{1}{\sigma} \qquad \qquad \Omega \ m$$

- [ ] #FORMULA Resistividad
$$R=\rho\dfrac{l}{A} $$

Todo material ohmico tiene una resistividad característica que depende de las propiedades del material y de la temperatura.
- [ ] #FORMULA 
$$\rho=\dfrac{m_e}{e²n\Delta t}$$

- [ ] #FORMULA 
$$\Delta{R}=\alpha R_0 \Delta{T}$$