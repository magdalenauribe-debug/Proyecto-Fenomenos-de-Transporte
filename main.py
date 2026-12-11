import numpy as np
import parametros as p
import matplotlib.pyplot as plt

#Discritización y generación de la matriz
#Para una columna de 2 metros usamos 200 nodos para que cada uno tenga una medida de 1 cm
n_z=201
dt=0.01

#Vector concentración de CO2 base
cz=np.linspace(0,p.L,n_z+1) #--------------> cA en el latex
dz=p.L/(n_z-1)

#Vector capacidad de adsorción de CO2 del pelet
qz=np.linspace(0,p.L,n_z+1) #-------------> qA en el latex
dt=p.L/(n_z-1)

#Vector de terminos independientes cz
B_cz=np.zeros(n_z+1)

#Vector de terminos independientes qz
B_qz=np.zeros(n_z+1)

#------------------------------------------------------------------------------
#Matriz de coeficientes para la concentración de CO2
A_cz=np.zeros([n_z + 1, n_z + 1])


#Generamos el algoritmo de iteraciones para rellerar 
#Usamos el metodo de i-1, i, i+1 pq asi vemso el cambio de un cm a otro en la columna
for i in range(1,n_z):
    A_cz[i,i-1]=1
    A_cz[i,i]=1
    A_cz[i,i+1]=1

#Relleno de vector de independientes (parte de de la ecuacion que no es la variable a calcular)
B_cz[1]=1

#Condiciones iniciales y de borde
A_cz[:,0]=0
A_cz[0,:]=0.15
A_cz[0]=0

#------------------------------------------------------------------------------
#Matriz de coeficientes para la capacidad de adsorción de CO2
A_qz=np.zeros([n_z + 1, n_z + 1])

#Generamos el algoritmo de iteraciones para rellerar 
for i in range(1,n_z):
    A_qz[i,i-1]=1
    A_qz[i,i]=1
    A_qz[i,i+1]=1

#Relleno de vector de independientes (parte de de la ecuacion que no es la variable a calcular)
B_qz[1]=1

#Condiciones iniciales y de borde
A_qz[:,0]=0
A_qz[0,:]=0.15
A_qz[0]=0
    
print(A_qz)
print(B_qz)
print(qz)

print(A_cz)
print(B_cz)
print(cz)

#------------------------------------------------------------------------------
#Perfil ene l tiempo
#Tiempo incial
t_0=0
t=t_0 

#Tiempo final
t_f=10

#Grabamos valores en el tiempo
write_interval=1

#Lista con lso tiempos de grabación
t_vec=[]

#Copia de la concentración 
C_old=np.copy(cz)

#Perfiles para cada tiempo de grabación
C_num=[]

#Evolucionamos el perfil en el tiempo
while t<t_f:
    C_new = C_old + (np.dot(A_cz, C_old) + B_cz)*dt
    C_new[-1]=(4*C_new[-2]-C_new[-3])/3

    #Actualización del tiempo
    t+=dt

    #Perfil de concetración Y tiempo
    if(t%write_interval)<0.9*dt:
        C_num.append(C_new)
        t_vec.append(t)
