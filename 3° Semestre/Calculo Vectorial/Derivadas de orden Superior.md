#DERIVADA_DE_ORDEN_SUPERIOR

Si $f$ es una función de dos variables, entonces sus derivadas parciales $fx \ y \ fy$ son también funciones de dos variables, de modo que sus parciales $(fx)_x$ , $(fx)_y$,  $(fy)_x$, $(fy)_y$ se llaman segundos derivadas parciales de $f$. 

Si $z=f(f,y)$, usamos la siguiente notación
$$(fx)x=fxx=f_{11}=\frac{\partial}{\partial x}(\frac{\partial f}{\partial x})=\frac{\partial² f}{\partial x²}=\frac{\partial²z}{\partial x²{}}$$

$$(fx)y=fxy=f_{12}=\frac{\partial}{\partial y}(\frac{\partial f}{\partial y})=\frac{\partial² f}{\partial y \ \partial x}=\frac{\partial²z}{\partial y \ \partial x{}}$$

$$(fy)x=fyx=f_{21}=\frac{\partial}{\partial x}(\frac{\partial f}{\partial y})=\frac{\partial² f}{\partial y \ \partial x}$$

$$(fy)y=fyy=f_{22}=\frac{\partial}{\partial y}(\frac{\partial f}{\partial y})=\frac{\partial² f}{\partial y²}$$

Ejercicio:
Determine las segundas derivadas parciales de $f(x,y)=x³+x²y³-2y²$

**Solución:** 
Las primeras derivadas son:
$\frac{\partial f}{\partial x}=3x²+2xy²$

$\frac{\partial f}{\partial y}=3x²y²-4y$

La segunda derivadas son:
$\frac{\partial² f}{\partial y \ \partial x}=6xy²$

$\frac{\partial² f}{\partial x \ \partial y}=6xy²$

$\frac{\partial² f}{\partial x²}=6x+2y³$

$\frac{\partial² f}{\partial y²}=6x²y-4$
 
Observemos que $fxy = fyx$. Esto no es coincidencia. Esto lo establece el siguiente teorema.

- [ ] #TEOREMA **De Clairaut**
Suponga que $f$ esta definida sobre un disco D que contiene al punto (a,b).
Si tanto $fx$ y $fy$ son continuas sobre D entonces:

$$\frac{\partial² f}{\partial y \ \partial x}=\frac{\partial² f}{\partial x \ \partial y}$$

