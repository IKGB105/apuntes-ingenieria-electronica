Supongamos que $z=f(x,y)$ es diferenciable en $x$ y $y$ donde $x=g(s,t)$ y $y=h(s,t)$ son funciones diferenciales en $s$ y $t$.

*Entonces:*
$$\frac{\partial z}{\partial s}=\frac{\partial z}{\partial x} \frac{dx}{ds} +\frac{\partial z}{\partial y}\frac{\partial y}{\partial s}$$

$$\frac{dz}{dt}=\frac{\partial z}{\partial x} \frac{dx}{dt} +\frac{\partial z}{\partial y}\frac{dy}{dt}$$

$x,y: R²---->R$

$f:R²---->R$

$(x,y)|---->f(x(s,t),\ y(s,t))$

$z=f(x(t), \ y(t))$

**Ejemplo:** Si $z=e^x$ sen y   donde $x=st²$ y $y=s²t$ calcule $\frac{\partial z}{\partial s}$ y $\frac{\partial z}{\partial t}$
Por la regla de la cadena: 
$$\frac{\partial z}{\partial s}=\frac{\partial z}{\partial x} \frac{\partial x}{\partial s} +\frac{\partial z}{\partial y}\frac{\partial y}{\partial s}$$

$=e^xseny(t²)+e^xcosy(2st)$

$=t²e^{st²}sen(s²t)+2ste^{st²}cos(s²t)$

y ahora
$\frac{\partial z}{\partial t}=e^xseny(2st)+e^xcosy(s²)$
$=2ste^{st²}sen(s²t)+$


El caso 2 de la regla de la cadena contiene tres tipos de variables: $s$ y $t$ son variables independientes $x$ y $y$ se llaman variables intermedias y $z$ esta variable independiente. Para recordar la regla de la cadena es util dibujar.

![[Regla de la cadena (Caso 2) 08-10-20241008083148299.png]]

**Regla de la cadena (Caso general)**
Supongamos que $u$ es una función derivable de $n$ variables $x_{1,} \ x_{2} \ ...\ , \ x_{0}$ y cada $x_j$
es una función derivable de $n$ variable, $t_{1,} \ t_{2} \ ...\ , \ t_{m}.$ Entonces $u$ es una función de  
$t_{1,} \ t_{2} \ ...\ , \ t_{m}.$  y $\frac{\partial u}{\partial t_{j}}= \sum_{j=1}^{n}* \frac{\partial z}{\partial x_j}\frac{\partial x_j}{\partial t_i}$

**Ejercicio:**
1. Ejerce la regla de la cadena para el caso donde $w=f(x,y,z,y)$, $x=x(u,v)$ , $y=y(u,v)$, $z=z(u,v)$, $t=t(u,v)$
![[Regla de la cadena (Caso 2) 08-10-20241008084618442.png]]

2. Si $g(s,t)=f(s²-t²,t²-s²)$ y $f$ es diferenciable, demuestre que $y$ satisface la ecuación
$$t \frac{\partial g}{\partial s}+s\frac{\partial g}{\partial t}=0$$
	**Sol:** Para facilitar la expresion de f, hacemos: $f(x,y)=f(x(s,t),y(s,t))$ donde 
	$x=x(s,t)=s²-t²$
	$y=y(s,t)=t²-s²$ 
	entonces necesitamos
	$$\frac{\partial g}{\partial s}=\frac{\partial g}{\partial x}\frac{\partial x}{\partial s}+\frac{\partial g}{\partial y}\frac{\partial y}{\partial s}$$
	
$$=\frac{\partial f}{\partial x}(2t)+\frac{\partial f}{\partial y}(-2s)$$

$$=2s\frac{\partial f}{\partial x}-2s\frac{\partial f}{\partial y}$$

	$$\frac{\partial g}{\partial t}=\frac{\partial g}{\partial x}\frac{\partial x}{\partial t}+\frac{\partial g}{\partial y}\frac{\partial y}{\partial t}$$


$$=\frac{\partial f}{\partial x}(-2t)+\frac{\partial f}{\partial y}(2t)$$

$$=-2t\frac{\partial f}{\partial x}+2t\frac{\partial f}{\partial y}$$

Asi: 
$$t\frac{\partial \ y}{\partial \ s}+\frac{\partial \ g}{\partial \ t}=t[2s\frac{\partial \ f}{\partial \ x}-2s\frac{\partial \ f}{\partial \ y}]+s[-2t\frac{\partial \ f}{\partial \ x}+2t\frac{\partial \ f}{\partial \ y}]$$

$$=2st\frac{\partial \ f}{\partial \ x}-2st\frac{\partial \ f}{\partial \ y}-2st\frac{\partial \ f}{\partial \ x}+2st\frac{\partial \ f}{\partial \ y}$$

$$=0$$