$\newcommand{\parcial}[2]{\dfrac{\partial #1}{\partial #2}}$
23-10-23
````col
```col-md
flexGrow=1
===
En la figura se muestran las secciones transversales de una familia de superficies equipotenciales igualmente separadas, siendo $dV$ la diferencia de potencia entre cada par de superficies adyacentes.

El campo eléctrico $\vec{E}$ en cualquier punto $P$ es perpendicular a la superficie equipotencial que pasa por $P$. Supongamos que una carga prueba $q_0$ tiene un desplazamiento $d\vec{s}$ de una superficie equipotencial a la superficie adyacente.
```
```col-md
flexGrow=1
===
![[Campo Eléctrico a partir del Potencial Eléctrico-20241023124901465.png]] 
```
````

Por un lado, el trabajo debido al campo eléctrico sobre la carga prueba durante el movimiento es $-q_0dV$, y por el otro, el trabajo se puede calcular como: $$q_{0\vec{E}}\cdot d\vec{S}=q_0Edscos\theta \ \text{ , igualando:}$$$$-q_0dV=q_{0}Edcos\theta$$$$Ecos\theta =-\dfrac{dV}{ds}$$
Pero $Ecos\theta$ es la componente de $\vec{E}$ paralela a la dirección de $d \vec{s}$ a la cual denotaremos por $E_s$, entonces:
````col
```col-md
flexGrow=1
===
![[Campo Eléctrico a partir del Potencial Eléctrico-20241023125951710.png|224]]
```
```col-md
flexGrow=1
===
Por un lado, el trabajo debido al campo eléctrico sobre la carga prueba durante el movimiento es $-q_0dV$, y por el otro, el trabajo se puede calcular como: $q_{0\vec{E}}\cdot d\vec{S}=q_0Edscos\theta$ , igualando:

$-q_0dV=q_{0}Edcos\theta$
$Ecos\theta =-\dfrac{dV}{ds}$

Pero $Ecos\theta$ es la componente de $\vec{E}$ paralela a la dirección de $d \vec{s}$ a la cual denotaremos por $E_s$, entonces:

$E_s=-\dfrac{dV}{ds}$
```
````

Normalmente el campo electrico depende de mas de una variable por lo cual es necesario utilizar derivadas parciales, entonces:
$$E_s=-\parcial{V}{s}$$

Si consideramos que la direccion de $d\vec{s}$ es en la direccion del eje $x$, entonces la componente en $x$ del campo electrico es:
$$E_x=-\parcial V{x}$$

De manera similar podemos obtener las componentes $y$ y $z$ del cmapo electrico, obteniendo:$$E_y=-\parcial{V}{y} \qquad \qquad y \qquad \qquad E_z=-\parcial{V}{z}$$
$$\vec{E}=E_{x} \ \hat i +E_{y} \ \hat j +E_{z} \ \hat k $$
$$=-\parcial{V}{x} \ \hat i-\parcial{V}{y} \ \hat j-\parcial{V}{z} \ \hat k$$
$$=-(\parcial{V}{x} \ \hat i+\parcial{V}{y} \ \hat j+\parcial{V}{z} \ \hat k)$$
$$=-\Delta V$$

$$\vec{E}=-\Delta V$$

