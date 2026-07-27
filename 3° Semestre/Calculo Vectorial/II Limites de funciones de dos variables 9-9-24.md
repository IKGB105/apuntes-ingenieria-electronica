
Si $f(x,y)=\dfrac{xy^2}{x^2+y^4}$ ¿Existe $lim_{(x,y) \to (0,0)}f(x,y)$?
$y=mx,m \in \mathbb{R}$
$\dfrac{x(mx)²}{x^2+m²x²}=\dfrac{m²x³}{x²+(m⁴x²)}=\dfrac{m²x³}{x²(1+m²)}=\dfrac{m²x}{1+m²}=0$

Esto no asegura que el limite existe y que sea cero. Analizemos otra trayectoria
$y=x²$
$\dfrac{x(x²)²}{x^2+x⁸}=\dfrac{x⁵}{x²(1+x⁶)}=\dfrac{x³}{x²(1+x⁶)}=\dfrac{x³}{1+x⁶}=0$
ahora si
$x=y²$
$\dfrac{y²(y)²}{y²+y²}=\dfrac{y⁴}{2y⁴}=\dfrac{1}{2}\nexists$

si $f(x,y) = \dfrac{3x²y}{x²+y²}$ ¿Existe $lim_{(x,y) \to (0,0)} f(x,y)$
$y=mx,m \in \mathbb{R}$
$$\dfrac{3x²(mx)}{x^2+m²x²}=\dfrac{3mx³}{x²(1+m²)}=\frac{3mx}{(1+m²)}=0$$

Esto no asegura que el limite existe y que sea cero. Analizemos otra trayectoria
$y=x²$
$$\dfrac{3x²(x²)}{x^2+x²}=\dfrac{3x⁴}{2x²}=\frac{3x^2}{2}=0$$

ahora si
$x=y²$
$$\dfrac{3y⁴(y)}{y^4+y²}=\dfrac{3y⁵}{y²(1+y²)}=\frac{3y^3}{(1+y²)}=0$$

![[Pasted image 20240909083836.png]]
Justo como en el caso de las funciones de una variable, el calculo de límites de las funciones de dos variables se puede simplificar en gran medida mediante el uso de las propiedades de los limites. Dichas leyes se pueden generalizar a las funciones de dos variables. 
El limite de una suma es la suma de los limites, el limite de un producto es el producto de los limites... y asi sucesivamente, En particular las ecuaciones siguientes son validas
$$lim_{(x,y) \to (0,0)}x=a$$
$$lim_{(x,y) \to (0,0)}y=b$$
$$lim_{(x,y) \to (0,0)}k=k$$

Si $$lim_{(x,y) \to (0,0)}f(x,y)=L_1$$ y
$$lim_{(x,y) \to (0,0)}g(x,y)=L_2$$

$$lim_{(x,y) \to (0,0)}f(x,y)+g(x,y)=L_1+L_2$$
$$lim_{(x,y) \to (0,0)}f(x,y)\cdot g(x,y)=L_{1} \cdot L_2$$




Recordemos que evaluar limites de funciones de una variable es facil cuando la función es continua en el punto que nos interesa pues tenemos la propiedad $lim_{x \to a} f(x)=f(a)$ que de hecho es la definición de continuidad.

### Función continua
Una función f de dos variables se dice continua en $(a,b)$ si
$lim_{(x,y) \to (a,b)} f(x,y)=f(a,b)$

Decimos que f es continua sobre D si f es continua en todos los puntos que pertenecen a D. 