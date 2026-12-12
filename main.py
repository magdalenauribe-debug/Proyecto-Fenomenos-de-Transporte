import numpy as np
import parametros as p
import matplotlib.pyplot as plt

#------------------------------------------------------------------------------
#Definicion de ecuaciones 

def b(T):
    return p.k3*np.exp(p.k4/T) 

def dq_dc(c,T):
    return p.q_s*b(T)*p.R*T/(1+b(T)*p.R*T*c)**2  

def dq_dT(c,T):
    return p.q_s*b(T)*p.R*c/(1+b(T)*p.R*T*c)**2*(1-p.k4/T)      




#Discritización y generación de la matriz
#Para una columna de 2 metros usamos 200 nodos para que cada uno tenga una medida de 1 cm
n_z=201
dt=0.01

#Vectos posiciones
z=np.linspace(0,p.L,n_z+1)

#Vector concentración de CO2 base
cz=np.zeros(n_z+1) #--------------> cA en el latex
dz=p.L/(n_z-1)

#Vector capacidad de adsorción de CO2 del pelet
qz=np.zeros(n_z+1) #-------------> qA en el latex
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
    A_cz[i,i-1]=p.u/(dz*(p.ep_t+p.rho_b*dq_dc(C_old[i],T_old[i])))
    A_cz[i,i]=-p.u/(dz*(p.ep_t+p.rho_b*dq_dc(C_old[i],T_old[i])))
    A_cz[i,i+1]=0

#Relleno de vector de independientes (parte de de la ecuacion que no es la variable a calcular)
B_cz[1]=p.rho_b*dq_dT(C_old[i],T_old[i])*(T_new[i]-T_old[i])/(dt*(p.ep_t+p.rho_b*dq_dc(C_old[i],T_old[i])))

#Condiciones iniciales y de borde
cz[0]=p.C_in

#------------------------------------------------------------------------------ (???)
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

#Matriz de coeficientes para la temperatura de la columna
a=p.u*p.c_T*p.c_g                         #[W/m^2*K]
A_Tz=np.zeros([n_z + 1, n_z + 1])

for i in range(1,n_z):
    A_Tz[i,i-1]= p.K_z/dz**2 + a/dz
    A_Tz[i,i]= -2*p.K_z/dz**2 - a/dz
    A_Tz[i,i+1]= p.K_z/dz**2


#------------------------------------------------------------------------------
#Perfil ene l tiempo
#Tiempo incial
t=0


#Tiempo final
t_f=60

#Grabamos valores en el tiempo
write_interval=10

#Lista con lso tiempos de grabación
t_vec=[]

#Copia de la concentración 
C_old=np.copy(cz)

#Perfiles para cada tiempo de grabación
C_num=[]

#Evolucionamos el perfil en el tiempo
while t<t_f:
    C_new=C_old+(np.dot(A_cz,C_old)+B_cz)*dt
    C_new[-1]=(4*C_new[-2]-C_new[-3])/3

    C_new[0]=0.15
    C_new[-1]=C_new[-2]
    C_old=C_new.copy()

    #Actualización del tiempo
    t+=dt

    #Perfil de concetración Y tiempo
    if(t%write_interval)<0.9*dt:
        C_num.append(C_new)
        t_vec.append(t)

#------------------------------------------------------------------------------
#Gráficos para video e informe
print("g")

#Concentración de z en el tiempo
fig,ax=plt.subplots(1,1,figsize=[5,4])

n_c=len(C_num)

for k in range(len(C_num)):
    plt.plot(z,C_num[k])

plt.xlabel('z [m]')
plt.ylabel('C [mol/m³]')
plt.title('Concentración en el tiempo')
plt.legend()
plt.show()


