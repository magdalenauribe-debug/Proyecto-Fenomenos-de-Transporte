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
n_z=101
dt=0.1

#Vectos posiciones
z=np.linspace(0,p.L,n_z+1)

#Vector concentración de CO2 base
cz=np.zeros(n_z+1) #--------------> cA en el latex
dz=p.L/(n_z)

#Vector de terminos independientes cz
B_cz=np.zeros(n_z+1)

#Vector de temperatura
Tz=np.zeros(n_z+1) #--------------> T en el latex

#Vector de terminos independientes Tz
B_Tz=np.zeros(n_z+1)

#------------------------------------------------------------------------------
#Matriz de coeficientes para la concentración de CO2
A_cz=np.zeros([n_z + 1, n_z + 1])

C_old=np.zeros(n_z+1)

#Matriz de coeficientes para la temperatura de la columna
a=p.u*p.C_in*p.c_g                         #[W/m^2*K]
A_Tz=np.zeros([n_z + 1, n_z + 1])

T_old=np.ones(n_z+1)*p.T_w

#------------------------------------------------------------------------------
#Perfil ene l tiempo
#Tiempo incial
t=0


#Tiempo final
t_f=20*60

#Grabamos valores en el tiempo
write_interval=2*60

#Lista con lso tiempos de grabación
t_vec=[]

#Copia de la concentración 
C_old=np.copy(cz)

#Perfiles para cada tiempo de grabación
C_num=[]

#Evolucionamos el perfil en el tiempo
while t<t_f:

    #Generamos el algoritmo de iteraciones para rellerar 
    #Usamos el metodo de i-1, i, i+1 pq asi vemso el cambio de un cm a otro en la columna
    T_new=T_old+(np.dot(A_Tz,T_old)+B_Tz)*dt
    T_new[-1]=(4*T_new[-2]-T_new[-3])/3 
    T_old=T_new.copy()

    for i in range(1,n_z):
        A_cz[i,i-1]=p.u/(dz*(p.ep_t+p.rho_b*dq_dc(C_old[i],T_old[i])))
        A_cz[i,i]=-p.u/(dz*(p.ep_t+p.rho_b*dq_dc(C_old[i],T_old[i])))
        A_cz[i,i+1]=0

        Ct=p.ep_t*(p.P/(p.R*p.T_w))*p.c_g+p.rho_b*(p.c_ps+p.c_pa*p.q_s*b(T_old[i])*p.R*T_old[i]*C_old[i]/(1+b(T_old[i])*p.R*T_old[i]*C_old[i]))
        A_Tz[i,i-1]= (p.K_z/dz**2 + a/dz)/Ct
        A_Tz[i,i]= (-2*p.K_z/dz**2 - a/dz)/Ct
        A_Tz[i,i+1]= (p.K_z/dz**2)/Ct

        #Relleno de vector de independientes (parte de de la ecuacion que no es la variable a calcular)
        B_cz[i]=p.rho_b*dq_dT(C_old[i],T_old[i])*(T_new[i]-T_old[i])/(dt*(p.ep_t+p.rho_b*dq_dc(C_old[i],T_old[i])))

        #Condiciones iniciales y de borde
    cz[0]=p.C_in

    C_new=C_old+(np.dot(A_cz,C_old)+B_cz)*dt
    C_new[0]=0.15
    C_new[-1]=C_new[-2]
    C_old=C_new.copy()

    #Actualización del tiempo
    t+=dt

    #Perfil de concetración Y tiempo
    if(t%write_interval)<dt:
        C_num.append(C_new)
        t_vec.append(t)

#------------------------------------------------------------------------------
#Gráficos para video e informe
print("g")

#Concentración de z en el tiempo
fig,ax=plt.subplots(1,1,figsize=[5,4])

n_c=len(C_num)

for k in range(len(C_num)):
    plt.plot(z,C_num[k],label='t=%.1f min' % (t_vec[k]/60))

plt.xlabel('z [m]')
plt.ylabel('C [mol/m³]')
plt.title('Concentración en el tiempo')
plt.legend()
plt.savefig('perfiles_concentracion.png', dpi=300, bbox_inches='tight')
plt.show()

