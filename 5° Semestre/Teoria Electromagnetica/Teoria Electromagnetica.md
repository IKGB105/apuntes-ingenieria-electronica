# Teoría Electromagnética

Resumen de: *Sistemas de coordenadas y álgebra vectorial · Ley de Coulomb y campo eléctrico · Ley de Gauss · Potencial eléctrico · Fuerza magnética · Ley de Biot-Savart · Ley de Ampère · Ecuaciones de Maxwell · Ley de Faraday · Corriente de desplazamiento · Ondas electromagnéticas*

> Basado en el cuaderno de clase (02/09/25 en adelante) y en las bitácoras de actividades de los 4 parciales.

---

## 1. Sistemas de coordenadas y álgebra vectorial

### 1.1 Coordenadas cartesianas $(x,y,z)$
Sistema ortogonal en 3D: los ejes coordenados forman 90° entre ellos. Rango: $\mathbb{R}^3$, $-\infty<x,y,z<\infty$.

Vectores unitarios $\{\hat{a}_x, \hat{a}_y, \hat{a}_z\}$ (equivalentes a $\hat{\imath},\hat{\jmath},\hat{k}$): son la base del sistema, ortogonales entre sí y de magnitud 1.

- Producto punto: $\hat a_x\cdot\hat a_x=1$, $\hat a_x\cdot\hat a_y=0$ (unitarios ortogonales)
- Producto cruz (regla de la mano derecha): $\hat a_x\times\hat a_y=\hat a_z,\quad \hat a_y\times\hat a_z=\hat a_x,\quad \hat a_z\times\hat a_x=\hat a_y$

Todo vector $\vec A$ se descompone como $\vec A = A_x\hat a_x+A_y\hat a_y+A_z\hat a_z=(A_x,A_y,A_z)$.

### 1.2 Coordenadas cilíndricas $(\rho,\phi,z)$
- $\rho$: distancia radial desde el eje $z$.
- $\phi$: ángulo azimutal medido en el plano $xy$ desde el eje $x$.
- $z$: igual que en cartesianas.

**Relación con cartesianas:**
$$x=\rho\cos\phi,\quad y=\rho\sin\phi,\quad z=z \qquad\qquad \rho=\sqrt{x^2+y^2},\quad \phi=\tan^{-1}\frac{y}{x}$$

**Transformación matricial de un vector** (cartesianas → cilíndricas y su inversa):
$$\begin{bmatrix}A_\rho\\A_\phi\\A_z\end{bmatrix}=\begin{bmatrix}\cos\phi&\sin\phi&0\\-\sin\phi&\cos\phi&0\\0&0&1\end{bmatrix}\begin{bmatrix}A_x\\A_y\\A_z\end{bmatrix}\qquad\begin{bmatrix}A_x\\A_y\\A_z\end{bmatrix}=\begin{bmatrix}\cos\phi&-\sin\phi&0\\\sin\phi&\cos\phi&0\\0&0&1\end{bmatrix}\begin{bmatrix}A_\rho\\A_\phi\\A_z\end{bmatrix}$$

![[Teoria Electromagnetica U_ Coordenadas Cilindricas-20260824150829.png]]

### 1.3 Coordenadas esféricas $(r,\theta,\phi)$
- $r$: distancia radial desde el origen.
- $\theta$: ángulo polar (colatitud), medido desde el eje $z$ hacia abajo, $0\le\theta\le\pi$.
- $\phi$: ángulo azimutal, igual definición que en cilíndricas.

**Relación con cartesianas:**
$$x=r\sin\theta\cos\phi,\quad y=r\sin\theta\sin\phi,\quad z=r\cos\theta$$
$$r=\sqrt{x^2+y^2+z^2},\quad \theta=\tan^{-1}\frac{\sqrt{x^2+y^2}}{z},\quad \phi=\tan^{-1}\frac{y}{x}$$

**Vectores unitarios** (ortogonales entre sí: $\hat r\cdot\hat\theta=\hat r\cdot\hat\phi=\hat\theta\cdot\hat\phi=0$):
$$\hat r=\sin\theta\cos\phi\,\hat x+\sin\theta\sin\phi\,\hat y+\cos\theta\,\hat z$$
$$\hat\theta=\cos\theta\cos\phi\,\hat x+\cos\theta\sin\phi\,\hat y-\sin\theta\,\hat z$$
$$\hat\phi=-\sin\phi\,\hat x+\cos\phi\,\hat y$$

**Transformación matricial de un vector:**
$$\begin{bmatrix}A_r\\A_\theta\\A_\phi\end{bmatrix}=\begin{bmatrix}\sin\theta\cos\phi&\sin\theta\sin\phi&\cos\theta\\\cos\theta\cos\phi&\cos\theta\sin\phi&-\sin\theta\\-\sin\phi&\cos\phi&0\end{bmatrix}\begin{bmatrix}A_x\\A_y\\A_z\end{bmatrix}$$

![[Teoria Electromagnetica U_ Coordenadas Esfericas-20260824150830.png]]

### 1.4 Diferenciales de longitud, área y volumen

| Sistema | $d\vec l$ | $dV$ |
|---|---|---|
| Cartesianas | $dx\,\hat a_x+dy\,\hat a_y+dz\,\hat a_z$ | $dx\,dy\,dz$ |
| Cilíndricas | $d\rho\,\hat a_\rho+\rho\,d\phi\,\hat a_\phi+dz\,\hat a_z$ | $\rho\,d\rho\,d\phi\,dz$ |
| Esféricas | $dr\,\hat a_r+r\,d\theta\,\hat a_\theta+r\sin\theta\,d\phi\,\hat a_\phi$ | $r^2\sin\theta\,dr\,d\theta\,d\phi$ |

Elementos de área diferencial (normal a cada dirección): cilíndricas $dS_\rho=\rho\,d\phi\,dz$, $dS_\phi=d\rho\,dz$, $dS_z=\rho\,d\rho\,d\phi$; esféricas $dS_r=r^2\sin\theta\,d\theta\,d\phi$.

### 1.5 Operador nabla: gradiente, divergencia, rotacional, laplaciano

**Gradiente** $\nabla V$ (apunta en la dirección de máximo crecimiento de un campo escalar):

| Sistema | $\nabla V$ |
|---|---|
| Cartesianas | $\dfrac{\partial V}{\partial x}\hat a_x+\dfrac{\partial V}{\partial y}\hat a_y+\dfrac{\partial V}{\partial z}\hat a_z$ |
| Cilíndricas | $\dfrac{\partial V}{\partial \rho}\hat a_\rho+\dfrac{1}{\rho}\dfrac{\partial V}{\partial \phi}\hat a_\phi+\dfrac{\partial V}{\partial z}\hat a_z$ |
| Esféricas | $\dfrac{\partial V}{\partial r}\hat a_r+\dfrac{1}{r}\dfrac{\partial V}{\partial \theta}\hat a_\theta+\dfrac{1}{r\sin\theta}\dfrac{\partial V}{\partial \phi}\hat a_\phi$ |

**Divergencia** $\nabla\cdot\vec A$ (mide fuentes/sumideros de flujo):

$$\nabla\cdot\vec A\Big|_{cart}=\frac{\partial A_x}{\partial x}+\frac{\partial A_y}{\partial y}+\frac{\partial A_z}{\partial z}$$
$$\nabla\cdot\vec A\Big|_{cil}=\frac{1}{\rho}\frac{\partial(\rho A_\rho)}{\partial \rho}+\frac{1}{\rho}\frac{\partial A_\phi}{\partial \phi}+\frac{\partial A_z}{\partial z}$$
$$\nabla\cdot\vec A\Big|_{esf}=\frac{1}{r^2}\frac{\partial(r^2A_r)}{\partial r}+\frac{1}{r\sin\theta}\frac{\partial(\sin\theta A_\theta)}{\partial \theta}+\frac{1}{r\sin\theta}\frac{\partial A_\phi}{\partial \phi}$$

**Rotacional** $\nabla\times\vec A$ (mide circulación/vórtice del campo), calculado como determinante:
$$\nabla\times\vec A\Big|_{cart}=\begin{vmatrix}\hat a_x&\hat a_y&\hat a_z\\\partial_x&\partial_y&\partial_z\\A_x&A_y&A_z\end{vmatrix}\qquad \nabla\times\vec A\Big|_{cil}=\frac{1}{\rho}\begin{vmatrix}\hat a_\rho&\rho\hat a_\phi&\hat a_z\\\partial_\rho&\partial_\phi&\partial_z\\A_\rho&\rho A_\phi&A_z\end{vmatrix}$$

**Laplaciano** de un escalar: $\nabla^2V=\nabla\cdot(\nabla V)$. De un vector: $\nabla^2\vec A=\nabla(\nabla\cdot\vec A)-\nabla\times(\nabla\times\vec A)$.

### 1.6 Identidades y teoremas integrales clave
$$\nabla\times(\nabla V)=0 \qquad\qquad \nabla\cdot(\nabla\times\vec A)=0$$

- **Teorema de la divergencia (Gauss):** $\displaystyle\oint_S \vec A\cdot d\vec S=\iiint_V(\nabla\cdot\vec A)\,dV$
- **Teorema de Stokes:** $\displaystyle\oint_L \vec A\cdot d\vec l=\iint_S(\nabla\times\vec A)\cdot d\vec S$

Estas identidades y teoremas son la base para pasar entre las formas **integral** y **diferencial** de todas las leyes del electromagnetismo (Gauss, Ampère, Faraday).

---

## 2. Campo eléctrico y Ley de Coulomb

**Ley de Coulomb** (fuerza entre dos cargas puntuales):
$$\vec F=k_e\frac{q_1q_2}{R^2}\hat a_R,\qquad k_e=\frac{1}{4\pi\varepsilon_0}\approx 8.99\times10^9\ \frac{N\cdot m^2}{C^2}$$

donde $\vec R=\vec r-\vec r'$ es el vector de la carga fuente al punto de observación (**convención Sadiku**: $\vec R_{dq\to P}=\vec r_P-\vec r_{dq}$).

**Campo eléctrico** de una carga puntual: $\vec E=k_e\dfrac{q}{R^2}\hat a_R$. Para varias cargas, superposición: $\vec E_T=\sum_i \vec E_i$.

**Campo por distribuciones continuas de carga** (integrando la contribución diferencial $d\vec E=k_e\dfrac{dq}{R^2}\hat a_R$):

| Distribución | Densidad | Campo |
|---|---|---|
| Lineal (1D) | $dq=\rho_L\,dl'$ | $\vec E=\displaystyle\int k_e\frac{\rho_L\,dl'}{\lvert\vec r-\vec r'\rvert^2}\hat a_R$ |
| Superficial (2D) | $dq=\rho_S\,dS'$ | $\vec E=\displaystyle\int k_e\frac{\rho_S\,dS'}{\lvert\vec r-\vec r'\rvert^2}\hat a_R$ |
| Volumétrica (3D) | $dq=\rho_V\,dV'$ | $\vec E=\displaystyle\int k_e\frac{\rho_V\,dV'}{\lvert\vec r-\vec r'\rvert^2}\hat a_R$ |

---

## 3. Ley de Gauss (electricidad)

**Forma integral:** $\displaystyle\oint_S \vec D\cdot d\vec S=Q_{enc}$, con $\vec D=\varepsilon_0\vec E$ en el vacío.

**Forma diferencial** (aplicando el teorema de la divergencia): $\nabla\cdot\vec D=\rho_v$.

Es la herramienta más eficiente para calcular $\vec E$ o $\vec D$ cuando hay **simetría** (esférica, cilíndrica o planar), eligiendo una superficie gaussiana adecuada. Aplicaciones típicas trabajadas: esfera cargada uniformemente, línea/cilindro infinito de carga, plano infinito de carga, cascarones concéntricos.

---

## 4. Potencial eléctrico

Relación fundamental campo–potencial:
$$V=-\int \vec E\cdot d\vec l \qquad\qquad \vec E=-\nabla V$$

El signo negativo indica que el campo eléctrico apunta en la dirección de **máxima disminución** del potencial. Potencial de una carga puntual: $V=k_e q/R$. Energía potencial de una carga en un campo: $W=qV$.

---

## 5. Fuerza magnética y movimiento de cargas

**Fuerza de Lorentz** (fuerza total eléctrica + magnética sobre una carga):
$$\vec F=q(\vec E+\vec v\times\vec B)$$

- Si solo hay campo magnético, la fuerza es perpendicular a $\vec v$ y a $\vec B$: no realiza trabajo, solo curva la trayectoria (movimiento circular/helicoidal de partículas cargadas).
- **Fuerza sobre un conductor con corriente:** $\vec F=I\displaystyle\int d\vec l\times\vec B$. Para un tramo recto en campo uniforme: $F=BIL\sin\theta$.

---

## 6. Ley de Biot-Savart

Campo magnético generado por un elemento de corriente:
$$d\vec H=\frac{I\,d\vec l\times\hat a_R}{4\pi R^2}\qquad\Rightarrow\qquad \vec H=\oint\frac{I\,d\vec l\times\hat a_R}{4\pi R^2}$$

**Caso clásico — hilo recto infinito:** $\vec H=\dfrac{I}{2\pi\rho}\hat a_\phi$ (dirección dada por la regla de la mano derecha, circulando alrededor del conductor).

Para dos conductores paralelos con corrientes (ida y retorno), el campo total en un punto es la **suma vectorial** de las contribuciones de cada uno, transformando cada $\hat a_\phi$ local a la base cartesiana común antes de sumar.

---

## 7. Ley de Ampère

**Forma integral:** $\displaystyle\oint_L \vec H\cdot d\vec l=I_{enc}$

**Forma diferencial:** $\nabla\times\vec H=\vec J$ (caso estático, sin corriente de desplazamiento)

Útil con simetría (análogo magnético de Gauss). Aplicaciones trabajadas: conductor cilíndrico recto, cable coaxial (campo entre y fuera de los conductores), solenoide.

---

## 8. Ley de Gauss para el magnetismo — no existen monopolos

$$\oint_S \vec B\cdot d\vec S=0 \qquad\qquad \nabla\cdot\vec B=0$$

Significa que **no existen cargas magnéticas aisladas** (monopolos): las líneas de campo magnético siempre se cierran sobre sí mismas. Se demuestra también a partir de la identidad vectorial $\nabla\cdot(\nabla\times\vec A)=0$, ya que $\vec B=\nabla\times\vec A$.

---

## 9. Potenciales magnéticos: escalar $V_m$ y vectorial $\vec A$

**Potencial escalar magnético** (solo válido en una región **sin corriente**, $\vec J=0$):
$$\vec H=-\nabla V_m \quad\text{si}\quad \vec J=0 \qquad\Rightarrow\qquad \nabla^2V_m=0\ \ (\text{unidades: Amperes})$$

**Potencial vectorial magnético** (válido siempre, aun con corriente):
$$\vec B=\nabla\times\vec A \qquad(\text{unidades de }\vec A:\ Wb/m)$$

Expresiones de $\vec A$ para corrientes de línea, superficie y volumen:
$$\vec A=\int_L\frac{\mu_0 I\,d\vec l}{4\pi R}\qquad \vec A=\int_S\frac{\mu_0 \vec K\,dS}{4\pi R}\qquad \vec A=\int_V\frac{\mu_0 \vec J\,dV}{4\pi R}$$

**Flujo magnético en términos de $\vec A$:** $\displaystyle\Psi=\iint_S\vec B\cdot d\vec S=\iint_S(\nabla\times\vec A)\cdot d\vec S=\oint_L\vec A\cdot d\vec l$

**Ecuación de Poisson vectorial** (relaciona $\vec A$ con la fuente de corriente): $\nabla^2\vec A=-\mu_0\vec J$

¿Cuándo usar $V_m$ o $\vec A$? Depende del problema: $V_m$ **solo** puede emplearse en una región sin corriente (sin origen de $\vec J$), mientras que $\vec A$ es de aplicación general.

---

## 10. Ecuaciones de Maxwell

### 10.1 Caso estático (independiente del tiempo)

| # | Forma diferencial | Forma integral | Ley |
|---|---|---|---|
| 1 | $\nabla\cdot\vec D=\rho_v$ | $\oint_S\vec D\cdot d\vec S=\int_V\rho_v\,dV$ | Gauss (eléctrica) |
| 2 | $\nabla\cdot\vec B=0$ | $\oint_S\vec B\cdot d\vec S=0$ | No monopolos magnéticos |
| 3 | $\nabla\times\vec E=0$ | $\oint_L\vec E\cdot d\vec l=0$ | Campo electrostático conservativo |
| 4 | $\nabla\times\vec H=\vec J$ | $\oint_L\vec H\cdot d\vec l=\int_S\vec J\cdot d\vec S$ | Ampère |

### 10.2 Caso generalizado (dependiente del tiempo)

| # | Forma diferencial | Forma integral | Ley |
|---|---|---|---|
| 1 | $\nabla\cdot\vec D=\rho_v$ | $\oint_S\vec D\cdot d\vec S=\int_V\rho_v\,dV$ | Gauss |
| 2 | $\nabla\cdot\vec B=0$ | $\oint_S\vec B\cdot d\vec S=0$ | No existen monopolos |
| 3 | $\nabla\times\vec E=-\dfrac{\partial\vec B}{\partial t}$ | $\oint_L\vec E\cdot d\vec l=-\dfrac{\partial}{\partial t}\displaystyle\int_S\vec B\cdot d\vec S$ | Faraday |
| 4 | $\nabla\times\vec H=\vec J+\dfrac{\partial\vec D}{\partial t}$ | $\oint_L\vec H\cdot d\vec l=\displaystyle\int_S\left(\vec J+\dfrac{\partial\vec D}{\partial t}\right)\cdot d\vec S$ | Ampère-Maxwell |

**Relaciones constitutivas** (para medios lineales, isótropos y homogéneos):
$$\vec D=\varepsilon\vec E=\varepsilon_0\vec E+\vec P\qquad\qquad \vec B=\mu\vec H=\mu_0(\vec H+\vec M)\qquad\qquad \vec J=\sigma\vec E+\rho_v\vec u$$

---

## 11. Ley de Faraday e inducción electromagnética

**Importancia histórica:** Michael Faraday (Londres) y Joseph Henry (Nueva York), 1831 — demostraron que electricidad y magnetismo **no son fenómenos separados**; es la base de la tecnología moderna (generadores, transformadores, motores).

**Ley de Faraday:**
$$V_{fem}=-\frac{d\lambda}{dt}=-N\frac{d\Psi}{dt}=\oint_L\vec E\cdot d\vec l=-\frac{d}{dt}\int_S\vec B\cdot d\vec S$$

donde $N$ = número de vueltas, $\Psi=\int_S\vec B\cdot d\vec S$ = flujo a través de cada espira.

**Ley de Lenz:** la corriente inducida circula en el sentido tal que el campo magnético que genera **se opone** al cambio del flujo original que la produjo.

El flujo magnético puede variar en el tiempo de **dos formas**, y la fem total es la suma de ambas contribuciones:

$$V_{fem}=-\int_S\frac{\partial\vec B}{\partial t}\cdot d\vec A \;-\; \oint_L(\vec v\times\vec B)\cdot d\vec l$$

| Tipo | Causa | Espira | Fórmula |
|---|---|---|---|
| **fem de transformador** | $\vec B(t)$ varía en el tiempo | Fija | $\Psi=\displaystyle\int\vec B(t)\cdot d\vec A$ |
| **fem de movimiento (motional)** | La espira/conductor se mueve dentro de $\vec B$ | Móvil | $\vec V_{ef}=\displaystyle\oint(\vec u\times\vec B)\cdot d\vec l$ |

**Ejemplo típico (generador rotativo):** espira de área $A$, $N$ vueltas, girando a $\omega$ en campo $\vec B$ normal al eje de rotación:
$$V_{ef}(t)=NAB\omega\sin(\omega t)\qquad V_{max}=NAB\omega$$

**Ejemplo motional emf** (varilla conductora moviéndose paralela a un cable largo con corriente $I$): se integra $\vec u\times\vec B$ a lo largo de la varilla, usando $\vec B=\dfrac{\mu_0I}{2\pi\rho}\hat a_\phi$ del propio cable — el resultado decae logarítmicamente con la distancia entre los radios inicial y final.

---

## 12. Corriente de desplazamiento

- **Densidad de corriente de conducción:** $\vec J=\sigma\vec E$ (movimiento ordenado de cargas libres por un campo eléctrico).
- **Densidad de corriente de convección:** $\vec J_{conv}=\rho_v\vec v$ (movimiento físico de cargas libres transportadas por un fluido o partícula).

**Ecuación de continuidad de corriente** (conservación de la carga eléctrica):
$$\nabla\cdot\vec J=-\frac{\partial \rho_v}{\partial t}$$

**¿Por qué Maxwell introdujo la corriente de desplazamiento?** Porque $\nabla\times\vec B=\mu_0\vec J$ no era consistente cuando existía un capacitor en el circuito (no hay $\vec J$ de conducción entre las placas). Se requiere:
$$\nabla\times\vec B=\mu_0(\vec J_c+\vec J_d)\qquad\qquad \vec J_d=\varepsilon_0\frac{\partial \vec E}{\partial t}=\frac{\partial \vec D}{\partial t}$$

Hertz confirmó experimentalmente su existencia hasta 1887 (en la época de Maxwell no existían instrumentos para medir un campo eléctrico variando tan rápido).

**Ejemplo de la existencia física de $J_d$:** dentro de un capacitor cargándose, el campo eléctrico variable entre placas actúa como una "corriente" que cierra el circuito magnéticamente, generando un campo $\vec H$ que rodea esa región, igual que lo haría una corriente de conducción.

---

## 13. Ondas electromagnéticas

### 13.1 Ecuación de onda (caso general 1D)
$$\frac{\partial^2 U(x,t)}{\partial x^2}=\frac{1}{c^2}\frac{\partial^2 U(x,t)}{\partial t^2}$$

**Solución general:** $U(x,t)=f(x-ct)+g(x+ct)$ — una onda viajando hacia $+x$ más otra hacia $-x$.

**Solución sinusoidal (fasor):** $U(x,t)=A\sin(kx-\omega t+\phi)$ o $U(x,t)=Ae^{i(kx-\omega t)}$, con:
$$k=\frac{2\pi}{\lambda}\ (\text{número de onda})\qquad \omega=\frac{2\pi}{T}=2\pi f\ (\text{frecuencia angular})\qquad c=\frac{\omega}{k}=\lambda f=\frac{\lambda}{T}$$

- $U(x,t_0)$ vs. $x$ (instantánea) → el período espacial es $\lambda$.
- $U(x_0,t)$ vs. $t$ (en un punto fijo) → el período temporal es $T$.
- Onda viajando a la **derecha**: $U(x,t)=A\cos(kx-\omega t+\phi)$. Hacia la **izquierda**: $U(x,t)=A\cos(kx+\omega t+\phi)$.

### 13.2 Propagación en dieléctricos disipativos (con pérdidas)

Un **dieléctrico disipativo** es un material lineal en el que, además de almacenar energía eléctrica, existe disipación óhmica de energía (conductividad $\sigma\ne0$).

**Ecuaciones de Maxwell en forma fasorial** (sin cargas libres):
$$\nabla\times\vec E=i\omega\mu\vec H\qquad\qquad \nabla\times\vec H=(\sigma-i\omega\varepsilon)\vec E$$

**Ecuación de onda para el fasor de $\vec E$:**
$$\nabla^2\vec E+\omega^2\mu\tilde\varepsilon\,\vec E=0 \qquad\text{con permitividad compleja } \tilde\varepsilon=\varepsilon+i\frac{\sigma}{\omega}$$

**Constante de propagación** (compleja): $\gamma^2=\omega^2\mu\left(\varepsilon+i\dfrac{\sigma}{\omega}\right)=\omega^2\mu\varepsilon+i\omega\mu\sigma$, con $\gamma=\alpha+i\beta\ \left[\dfrac{Np}{m}\right]$

- $\alpha$ = constante de **atenuación**
- $\beta$ = constante de **fase**

**Onda que se propaga solo en $+z$, campo con una sola componente en $x$:**
$$\tilde E_x(z)=\tilde E_0\,e^{-\gamma z}\qquad\Rightarrow\qquad \vec E(z,t)=\hat x\lvert E_0\rvert e^{-\alpha z}\cos(\omega t-\beta z+\phi)$$
$$\vec H(z,t)=\hat y\lvert H_0\rvert e^{-\alpha z}\cos(\omega t-\beta z+\phi_H)$$

**Impedancia intrínseca del medio:** $\eta=\sqrt{\dfrac{\mu}{\varepsilon}}$ o $\eta=\dfrac{\omega\mu}{\gamma}$

### 13.3 Onda plana uniforme en el vacío

Caso particular: $\sigma=0$, $\varepsilon=\varepsilon_0$, $\mu=\mu_0$ (medio sin pérdidas) $\Rightarrow\gamma=i\beta=ik$ (puramente imaginaria, sin atenuación):
$$k=\omega\sqrt{\mu_0\varepsilon_0}\qquad\qquad c=\frac{1}{\sqrt{\mu_0\varepsilon_0}}\approx 3\times10^8\ m/s$$

**Soluciones de onda:**
$$\vec E(z,t)=\hat a_x E_0\cos(\omega t-kz+\phi)\qquad\qquad \vec H(z,t)=\hat a_y H_0\cos(\omega t-kz+\phi)\qquad E_0=\eta_0H_0$$

**Impedancia intrínseca del vacío:** $\eta_0=\sqrt{\dfrac{\mu_0}{\varepsilon_0}}\approx 377\ \Omega$

**Relaciones entre los vectores unitarios de la onda:**
$$\hat E\perp\hat H\qquad \hat E\perp\hat k\qquad \hat H\perp\hat k\qquad \hat k=\hat E\times\hat H$$

**Onda Electromagnética Transversal (TEM):** $E_z=0$, $H_z=0$ — ni $\vec E$ ni $\vec H$ tienen componente en la dirección de propagación $z$.

**Onda plana uniforme:** $\vec E(z,t)=\vec E_0\,e^{i(\omega t-kz)}$ — $\vec E$ y $\vec H$ tienen la misma magnitud en todo punto transversal a un plano $z=$ constante. Es una idealización física válida **lejos de la fuente**.

![[Teoria Electromagnetica U_ Propagacion Onda Plana-20260824150831.png]]

> Nota: hacia el final del cuaderno principal se repasan **números complejos e identidad de Euler** ($e^{i\theta}=\cos\theta+i\sin\theta$) como herramienta matemática para representar cantidades sinusoidales como fasores — base de todo el análisis de la sección 13.

---

## Preguntas conceptuales clave (de las bitácoras de actividades)

| Pregunta | Respuesta corta |
|---|---|
| ¿Cuáles son las dos identidades vectoriales fundamentales de rotacional/divergencia? | $\nabla\times(\nabla V)=0$ y $\nabla\cdot(\nabla\times\vec A)=0$ |
| ¿Cuándo se usa el potencial escalar $V_m$ vs. el vectorial $\vec A$? | $V_m$ solo es válido en una región **sin** densidad de corriente ($\vec J=0$); $\vec A$ aplica siempre |
| ¿Por qué Maxwell introdujo la corriente de desplazamiento? | Porque $\nabla\times\vec B=\mu_0\vec J$ no considera la corriente dentro de un capacitor; se requiere sumar $\vec J_d=\partial\vec D/\partial t$ |
| ¿Qué es un dieléctrico disipativo? | Material lineal que, además de almacenar energía eléctrica, disipa energía óhmicamente ($\sigma\neq0$) |
| ¿Qué transporta una onda electromagnética? | Energía e información, propagándose como perturbación en el espacio y el tiempo a través de un medio |
| ¿Qué es una onda plana uniforme y por qué es una idealización? | Onda con $\vec E$ y $\vec H$ de igual magnitud en todo el plano transversal; es válida solo lejos de la fuente |
| ¿Cuál es la impedancia intrínseca del vacío? | $\eta_0=\sqrt{\mu_0/\varepsilon_0}\approx377\ \Omega$ |
| ¿Qué establece la ecuación de continuidad de corriente? | La conservación de la carga eléctrica: $\nabla\cdot\vec J=-\partial\rho_v/\partial t$ |

---

## Notas de examen / puntos clave

- **Coordenadas:** siempre verificar el rango angular correcto — $\theta\in[0,\pi]$ en esféricas (colatitud), $\phi\in[0,2\pi)$ en cilíndricas/esféricas. Las matrices de transformación de vectores son **ortogonales**, por lo que la inversa es la transpuesta.
- **Gauss (eléctrico) vs. Ampère (magnético):** ambos son consecuencia de aplicar el teorema de la divergencia/Stokes a las ecuaciones de Maxwell; se usan cuando hay simetría suficiente para sacar el campo de la integral.
- $\nabla\cdot\vec B=0$ es la razón matemática/física por la que **no existen monopolos magnéticos** — todas las líneas de $\vec B$ se cierran sobre sí mismas.
- **Faraday:** distinguir siempre si la fem es de **transformador** (campo variable, espira fija), **de movimiento** (espira móvil en campo estático), o una combinación de ambas (fórmula general con dos términos).
- La **corriente de desplazamiento** es lo que permite que la Ley de Ampère sea consistente en presencia de capacitores — es el "puente" conceptual entre electricidad y magnetismo dependientes del tiempo.
- Las 4 ecuaciones de Maxwell generalizadas (dependientes del tiempo) son el resultado final de todo el curso: Gauss eléctrico, no monopolos, Faraday, y Ampère-Maxwell.
- En propagación de ondas: $\gamma=\alpha+i\beta$ — $\alpha$ (atenuación) es cero solo en medios sin pérdidas (vacío, dieléctricos ideales); en medios con conductividad $\sigma\neq0$ la onda se atenúa exponencialmente con $e^{-\alpha z}$.
- En el vacío, $\vec E$, $\vec H$ y la dirección de propagación $\hat k$ son siempre mutuamente perpendiculares, con $\hat k=\hat E\times\hat H$ (regla de la mano derecha) y $E_0=\eta_0 H_0$.
