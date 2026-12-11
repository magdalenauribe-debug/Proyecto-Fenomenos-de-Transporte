import numpy as np
import parametros as p
import matplotlib.pyplot as plt

#Discritización y generación de la matriz
#Para una columna de 2 metros usamos 200 nodos para que cada uno tenga una medida de 1 cm
n_z=201
dt=0.01

#Vector concentración de CO2 base
cz=np.linspace(0,p.L,n_z+1)
dz=p.L/(n_z-1)

#Vector CO2 adsorvido por el pelet!!
ct=np.linspace(0,p.L,n_z+1)
dt=p.L/(n_z-1)

#Vector de terminos independientes
B=np.zeros(n_z+1)

#Tiempo incial
t_0=0

#Tiempo final
t_f=1000 #por definir!!

#------------------------------------------------------------------------------
#Matriz de coeficientes
A=np.zeros([n_z + 1, n_z + 1])

#Generamos el algoritmo de iteraciones para llenerar 
#Usamos el metodo de i-1, i, i+1 pq asi vemso el cambio de un cm a otro en la columna
for i in range(1,n_z):
    A[i,i-1]=1
    A[i,i]=1
    A[i,i+1]=1  

#Relleno de vector de independientes (parte de de la ecuacion que no depende de la variable a calcular)
B[1]=1

#------------------------------------------------------------------------------
#Condiciones iniciales y de borde (terminar!)
#masa
A[:,0]=0
A[0,:]=0.15
A[0]=0

print(A)
print(B)
print(cz)

#------------------------------------------------------------------------------
#Graficamos la concentración de CO2 a lo largo de la columna
plt.plot(cz)
plt.xlabel('z (cm)')
plt.ylabel('Concentración de CO2')
plt.title('Distribución de la concentración de CO2 en la columna')
plt.show()

