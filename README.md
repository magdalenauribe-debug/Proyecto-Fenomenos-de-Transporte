# Proyecto-Fenomenos-de-Transporte
## 1. Descripción del proyecto y su relevancia sustentable

Durante 2022, las emisiones nacionales de Gases de Efecto Invernadero (GEI) alcanzaron las 111.049 ktCO2eq, lo que representa un incremento del 135 % respecto de 1990 y del 7,1% en comparación con 2020 [3], una tendencia que indica que seguirán aumentando si no se aplica alguna estrategia al respecto. El sector de producción de energía fue el que generó la mayor parte de estas emisiones en Chile, representando un 77% de las mismas, y se determinó que un 76% de estos gases está compuesto por dióxido de carbono [3], dejándolo como el principal gas de efecto invernadero emitido en el país.

Frente a esta problemática, Chile ha establecido compromisos de mitigación mediante la Estrategia Climática de Largo Plazo (ECLP) y la Ley Marco de Cambio Climático [1]. Para poder cumplir estos objetivos se requiere implementar tecnologías capaces de capturar estos gases. Una de las alternativas tecnológicas es el uso de columnas de lecho fijo [4], el gas de combustión atraviesa un lecho de adsorbente sólido que retiene el CO₂ hasta saturarse, y luego la columna se regenera. Este proyecto modela la captura de CO₂ post-combustión (15 % CO₂ en N₂) en una columna de zeolita 13X [8][9], mediante un modelo 1-D no estacionario que acopla la transferencia de masa (CO₂ en el gas y adsorbido), de energía (calor de adsorción) y de momentum (ecuación de Ergun), resuelto con diferencias finitas en Python.

### Declaración de uso de IA

En este proyecto se usó Claude (Anthropic) como apoyo para revisar la discretización, generar el esquema gráfico del sistema incluyendo los fluxes y estructurar el código. Todo el contenido fue revisado, ejecutado y validado por los integrantes del grupo.

## 2. Explicación del sistema físico modelado

Para el proceso de adsorción se toma en consideración un sistema de lecho fijo de forma cilíndrica,
atravesado por un gas de forma ascendente. A medida que va avanzando, el CO2 es adsorbido
por el material adsorbente (zeolita 13X). Para el modelo se toma como supuesto que la dirección
de avance del proceso es unidireccional, de modo que solo hay variaciones en el eje z. 
El sistema modelado es 1-D no estacionario.

### Supuestos:
1. Estado no estacionario.
2. v = (0, 0, vz ).
3. El aire esta compuesto de dióxido de carbono y nitrógeno.
4. Proceso no isotérmico.
5. Presión constante en el tiempo.
6. Temperatura de pared constante.
7. Temperatura de gases y sólido es la misma.
8. Únicamente es adsorbido CO2 por el material adsorbente.
9. Capacidades caloríficas constantes.
10. Calor de adsorción constante.
11. Gas ideal.
12. Sistema simétrico.
13. Efecto gravitacional despreciable.

### Nomeclatura

### Balance de masa de CO₂
El CO₂ avanza por convección a lo largo del lecho y pasa de la fase gas a la fase adsorbida. Como resultado, se forma un frente de concentración que recorre la columna.

$$
\varepsilon_t \frac{\partial c_A}{\partial t} + \rho_b \frac{\partial q_A}{\partial t} + u\frac{\partial c_A}{\partial z} = 0
$$

### Balance de energía 
La adsorción es exotérmica ($\Delta H = -37{,}2$ kJ/mol). El calor liberado eleva la temperatura del lecho, y este calor viaja por convección con el gas y por conducción axial. Como la capacidad de adsorción disminuye al aumentar $T$, los balances de masa y energía quedan **acoplados**.

$$
\left[\varepsilon_t c_T C_g + \rho_b\left(c_{ps} + C_{pa}\, q_A\right)\right]\frac{\partial T}{\partial t}
= K_z\frac{\partial^2 T}{\partial z^2} - u\, c_T C_g\frac{\partial T}{\partial z} + \rho_b(-\Delta H)\frac{\partial q_A}{\partial t}
$$

### Balance de momentum
El gas pierde presión al atravesar el lecho empacado. Esta caída se estima con la ecuación de Ergun.

$$
-\frac{dP}{dz} = \frac{150\,\mu\,(1-\varepsilon_b)^2}{\varepsilon_b^3\, d_p^2}\,u + \frac{1{,}75\,\rho\,(1-\varepsilon_b)}{\varepsilon_b^3\, d_p}\,u^2
$$

### Condiciones de Borde

| | Concentración | Temperatura | Presión |
|---|---|---|---|
| Inicial ($t=0$) | $c_A(z,0) = 0$, $q_A(z,0)=0$ (lecho limpio) | $T(z,0) = T_F$ | — |
| Entrada ($z=0$) | $c_A(0,t) = y_{CO_2}\, c_T$ | $K_z \left.\frac{\partial T}{\partial z}\right\rvert_{0} = u\, c_T C_g\,\big(T(0,t) - T_F\big)$ | $P(0) = P_{in}$ |
| Salida ($z=L$) | No requiere condición (ecuación hiperbólica) | $\left.\frac{\partial T}{\partial z}\right\rvert_{L} = 0$ | — |

### Esquema gráfico del sistema 

### Esquema del sistema

![Esquema del sistema modelado](esquema_sistema.png)

*Figura 1. Columna de lecho fijo con zeolita 13X y elemento diferencial $\Delta z$. Se muestran los flujos de masa (azul), energía (rojo) y cantidad de movimiento (verde), las condiciones de borde en $z=0$ y $z=L$ y la condición inicial.*

## 3. Descripción del método numérico



### Aproximaciones de las derivadas 

En la tabla, $\phi$ representa una variable genérica que puede ser la concentración de CO₂ ($c_A$) o la temperatura ($T$), ya que ambas se discretizan de la misma forma en el tiempo y en el término convectivo. El subíndice $i$ indica la posición del nodo en la columna ($z_i = i\,\Delta z$) y el superíndice $j$ indica el instante de tiempo ($t^j = j\,\Delta t$). Por ejemplo, $\phi_i^{j+1}$ corresponde a $c_i^{j+1}$ o $T_i^{j+1}$: el valor en el nodo $i$ en el paso de tiempo siguiente. La segunda derivada solo aparece en el balance de energía, por lo que se escribe directamente para $T$.

| Término | Aproximación | Orden |
|---|---|---|
| $\partial \phi/\partial t$ | Euler explícito (hacia adelante): $\dfrac{\phi_i^{j+1}-\phi_i^j}{\Delta t}$ | $O(\Delta t)$ |
| $\partial \phi/\partial z$ (convección) | Upwind (hacia atrás, en el sentido del flujo): $\dfrac{\phi_i^j-\phi_{i-1}^j}{\Delta z}$ | $O(\Delta z)$ |
| $\partial^2 T/\partial z^2$ (conducción) | Diferencia central: $\dfrac{T_{i+1}^j-2T_i^j+T_{i-1}^j}{\Delta z^2}$ | $O(\Delta z^2)$ |

### Discretización del balance de masa

Con la regla de la cadena, $\partial q_A/\partial t = \alpha\,\partial c_A/\partial t + \beta\,\partial T/\partial t$, el balance de masa en el nodo $i$ queda:

$$
\left(\varepsilon_t + \rho_b\alpha_i^j\right)\frac{c_i^{j+1}-c_i^j}{\Delta t}
+ \rho_b\beta_i^j\,\frac{T_i^{j+1}-T_i^j}{\Delta t}
+ u\,\frac{c_i^j - c_{i-1}^j}{\Delta z} = 0
$$

donde

$$
\alpha_i^j = \frac{q_s\,b_i R T_i^j}{\left(1+b_i R T_i^j c_i^j\right)^2},
\qquad
\beta_i^j = \frac{q_s\,b_i R\, c_i^j}{\left(1+b_i R T_i^j c_i^j\right)^2}\left(1-\frac{k_4}{T_i^j}\right),
\qquad
b_i = k_3\,e^{k_4/T_i^j}
$$

### Discretización del balance de energía 

$$
\tilde C_i^j\,\frac{T_i^{j+1}-T_i^j}{\Delta t}
= K_z\,\frac{T_{i+1}^j-2T_i^j+T_{i-1}^j}{\Delta z^2}
- u\,c_T C_g\,\frac{T_i^j - T_{i-1}^j}{\Delta z}
+ \rho_b(-\Delta H)\,\alpha_i^j\,\frac{c_i^{j+1}-c_i^j}{\Delta t}
$$

donde

$$
C_i^j = \varepsilon_t c_T C_g + \rho_b\left(c_{ps} + C_{pa}\,q_i^j\right),
\qquad
\tilde C_i^j = C_i^j - \rho_b(-\Delta H)\,\beta_i^j
$$

$C_i^j$ es la capacidad calorífica volumétrica del nodo. $\tilde C_i^j$ es la capacidad calorífica **efectiva**: incluye el calor que se absorbe o libera porque $q_A$ cambia con la temperatura.

### Discretización de las condiciones borde

- **Entrada, concentración:** $c_0^{j} = y_{CO_2}\,c_T$.
- **Entrada, temperatura (Danckwerts):** se usa una diferencia hacia adelante de segundo orden, $\partial T/\partial z|_0 \approx (-3T_0+4T_1-T_2)/(2\Delta z)$, y se obtiene
  $$
  T_0^{j} = \frac{4T_1^{j} - T_2^{j} + \gamma\,T_F}{3+\gamma},\qquad \gamma = \frac{2\,\Delta z\,u\,c_T C_g}{K_z}
  $$
- **Salida, temperatura:** $\partial T/\partial z|_L = 0$ con una diferencia hacia atrás de segundo orden, que da $T_{n_z}^{j} = \dfrac{4T_{n_z-1}^{j} - T_{n_z-2}^{j}}{3}$.
- **Salida, concentración:** no requiere condición, porque el esquema upwind solo usa información aguas arriba.

## 4. Análisis de independencia de grilla

## 5. Instrucciones para ejecutar el código

### Requisitos 
| Software | Versión probada |
|---|---|
| Python | 3.13 |
| NumPy | 2.5 |
| Matplotlib | 3.11 |

### Librerias necesarias 

| Librería | Uso en el código |
|---|---|
| `numpy` | Vectores y matrices de la malla (`np.zeros`, `np.linspace`), producto matriz–vector (`np.dot`) y funciones de la isoterma (`np.exp`) |
| `matplotlib` | Gráficos de los perfiles de concentración y de la independencia de grilla (`matplotlib.pyplot`) |

### Repositorio
Proyecto-Fenomenos-de-Transporte/
├── parametros.py            # Parámetros físicos y de operación (no se ejecuta)
├── main.py                  # Simulación principal
├── analisis_de_grilla.py    # Análisis de independencia de grilla
├── requirements.txt         # Librerías necesarias
├── esquema_sistema.png      # Figura 1 del README
├── independencia_grilla.png # Figura 2 (la genera analisis_de_grilla.py)
└── README.md

#### Orden de ejecución 
Los scripts se ejecutan **desde la carpeta del repositorio**, porque importan `parametros.py`.

1. **`main.py`, la simulación principal:**
Resuelve los balances acoplados de masa y energía con $n_z = 200$ y $\Delta t = 0{,}05$ s, y grafica los perfiles de concentración $c_A(z)$ en distintos tiempos.
2. **`analisis_de_grilla.py`, el análisis de independencia de grilla:**
   Repite la simulación con $n_z$ = 25, 50, 100, 200 y 400. Imprime en la terminal la tabla con el tiempo de ruptura, la temperatura máxima y el cambio relativo entre mallas, y guarda la figura `independencia_grilla.png`.

## 6. Gráficos y tablas 
## 7. Bibliografía

[1] Ministerio del Medio Ambiente. (2025, 20 de septiembre). Decreto N.º 28: Aprueba
actualización de la Contribución Determinada a Nivel Nacional de Chile 2025. Biblioteca del
Congreso Nacional de Chile. https://www.bcn.cl/leychile/navegar?idNorma=1216833

[2] GEA. (s. f.). Lavador de columna empacada.
https://www.gea.com/es/products/emission-control/gas-scrubbers/packed-column-scrubber-absorption/

[3] Ministerio del Medio Ambiente. (2024). Principales resultados: Inventario Nacional de
Gases de Efecto Invernadero de Chile 1990–2022. Sistema Nacional de Inventarios de Gases de
Efecto Invernadero. https://snichile.mma.gob.cl/resultados-principales/

[4] Danish, M., Parthasarthy, V., & Al Mesfer, M. K. (2021). CO2 capture by low-cost date
pits-based activated carbon and silica gel. Materials, 14(14), 3885.
https://doi.org/10.3390/ma14143885

[5] Nadamani, M. N., Shadloo, M. S., & Dbouk, T. (2025). A review on theoretical and
computational fluid dynamics modeling of coupled heat and mass transfer in fixed beds of
adsorbing porous media. Energies, 18(24), 6418. https://doi.org/10.3390/en18246418

[6] Elsevier. (s. f.). Ergun equation: An overview. ScienceDirect Topics. Recuperado el 16 de
noviembre de 2026, de https://www.sciencedirect.com/topics/engineering/ergun-equation

[7] Casas, N., Schell, J., Pini, R., & Mazzotti, M. (2012). Fixed bed adsorption of CO2/H2
mixtures on activated carbon: Experiments and modeling. Adsorption, 18, 143–161.
https://doi.org/10.1007/s10450-012-9389-z

[8] Pérez-Botella, E., Valencia, S., & Rey, F. (2022). Zeolites in adsorption processes:
State of the art and future prospects. Chemical Reviews, 122(24), 17647–17695.
https://doi.org/10.1021/acs.chemrev.2c00140

[9] Nazari, N. S., Afshari, F., Mahmoudkhani, M., & Ghaemi, A. (2024). Optimization of carbon
dioxide adsorption from industrial flue gas using zeolite 13X: A simulation study with Aspen
Adsorption and response surface methodology. Results in Engineering, 24, 103206.
https://doi.org/10.1016/j.rineng.2024.103206

[10] Cavenati, S., Grande, C. A., & Rodrigues, A. E. (2004). Adsorption equilibrium of
methane, carbon dioxide, and nitrogen on zeolite 13X at high pressures. Journal of Chemical &
Engineering Data, 49(4), 1095–1101. https://doi.org/10.1021/je0498917

[11] Wilkins, N. S., & Rajendran, A. (2019). Measurement of competitive CO2 and N2 adsorption
on Zeolite 13X for post-combustion CO2 capture. Adsorption, 25, 115–133.
https://doi.org/10.1007/s10450-018-00004-2

[12] Dantas, T. L. P., et al. (2011). Modeling of the fixed-bed adsorption of carbon dioxide
and a carbon dioxide-nitrogen mixture on zeolite 13X. Brazilian Journal of Chemical
Engineering. https://scielo.br/j/bjce/a/RBxBDJ3CVLbYJSmrzwPw9sN/?lang=en

[13] Massman, W. J. (1998). A review of the molecular diffusivities of H2O, CO2, CH4, CO, O3,
SO2, NH3, N2O, NO, and NO2 in air, O2 and N2 near STP. Atmospheric Environment, 32(6),
1111–1127. https://doi.org/10.1016/S1352-2310(97)00391-9

[14] Linstrom, P. J., & Mallard, W. G. (Eds.). (s. f.). NIST Chemistry WebBook, NIST Standard
Reference Database Number 69. National Institute of Standards and Technology.
https://webbook.nist.gov/chemistry/