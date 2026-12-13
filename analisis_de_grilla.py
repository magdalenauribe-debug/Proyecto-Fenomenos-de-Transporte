import numpy as np
import parametros as p
import matplotlib.pyplot as plt

#------------------------------------------------------------------------------
#ANÁLISIS DE INDEPENDENCIA DE GRILLA
#Criterio: cambio relativo < 1 % respecto de la malla con el doble de nodos.
#------------------------------------------------------------------------------

mallas=[25,50,100,200,400]       #valores de n_z 
t_f_grilla=40*60                 #[s] tiempo simulado 
criterio=1.0                     #[%]
res_t=[]                         #tiempo de ruptura de cada malla [min]
res_T=[]                         #temperatura máxima de cada malla [K]

#------------------------------------------------------------------------------
#Definicion de ecuaciones

def b(T):
    return p.k3*np.exp(p.k4/T)

def dq_dc(c,T):
    return p.q_s*b(T)*p.R*T/(1+b(T)*p.R*T*c)**2

def dq_dT(c,T):
    return p.q_s*b(T)*p.R*c/(1+b(T)*p.R*T*c)**2*(1-p.k4/T)

def q_eq(c,T):                                       #<-- CAMBIO: isoterma, para calcular C
    return p.q_s*b(T)*p.R*T*c/(1+b(T)*p.R*T*c)

c_ent=0.15*p.C_in                                    #<-- CAMBIO: CO2 a la entrada (15 % de C_in=48)

for n_z in mallas:
    #================== CÓDIGO DEL MAIN ==================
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

    #Matriz de coeficientes para la concentración de CO2
    A_cz=np.zeros([n_z + 1, n_z + 1])

    C_old=np.zeros(n_z+1)

    #Matriz de coeficientes para la temperatura de la columna
    a=p.u*p.C_in*p.c_g                         #[W/m^2*K]   <-- CAMBIO: u*c_T*c_g (C_in=48 es c_T)
    A_Tz=np.zeros([n_z + 1, n_z + 1])

    T_old=np.ones(n_z+1)*p.T_e                                 #<-- CAMBIO: CI T(z,0)=T_e (antes T_w)

    gamma=2*dz*a/p.K_z                                         #<-- CAMBIO: para la CB de entrada de T

    #Tiempo incial y final
    t=0
    t_f=t_f_grilla

    #Copia de la concentración
    cz[0]=c_ent                                                #<-- CAMBIO: CB de entrada antes de copiar
    C_old=np.copy(cz)

    t_rup=np.nan                 #tiempo de ruptura [s]
    T_max=-np.inf                #temperatura máxima [K]

    #Evolucionamos el perfil en el tiempo
    while t<t_f:
        #<-- CAMBIO: alfa, beta y capacidades caloríficas en el tiempo j (latex)
        alfa=dq_dc(C_old,T_old)
        beta=dq_dT(C_old,T_old)
        Cap=p.ep_t*p.C_in*p.c_g+p.rho_b*(p.c_ps+p.c_pa*q_eq(C_old,T_old))   #C
        C_til=Cap-p.rho_b*(-p.H)*beta                                      #C~

        for i in range(1,n_z+1):                               #<-- CAMBIO: incluye el último nodo
            A_cz[i,i-1]=p.u/(dz*(p.ep_t+p.rho_b*alfa[i]))
            A_cz[i,i]=-p.u/(dz*(p.ep_t+p.rho_b*alfa[i]))
            if i<n_z:
                A_Tz[i,i-1]= p.K_z/dz**2 + a/dz
                A_Tz[i,i]= -2*p.K_z/dz**2 - a/dz
                A_Tz[i,i+1]= p.K_z/dz**2

        #<-- CAMBIO: energía dividida por C~ y con el calor de adsorción
        #(la pared no se incluye: parametros.py no tiene r_in)
        masa=np.dot(A_cz,C_old)
        den_T=C_til+p.rho_b**2*(-p.H)*alfa*beta/(p.ep_t+p.rho_b*alfa)
        T_new=T_old+(np.dot(A_Tz,T_old)+B_Tz+p.rho_b*(-p.H)*alfa*masa)*dt/den_T
        T_new[0]=(4*T_new[1]-T_new[2]+gamma*p.T_e)/(3+gamma)   #<-- CAMBIO: CB entrada (Danckwerts)
        T_new[-1]=(4*T_new[-2]-T_new[-3])/3

        #<-- CAMBIO: signo negativo, y T_old todavía es el del tiempo j
        for i in range(1,n_z+1):
            B_cz[i]=-p.rho_b*beta[i]*(T_new[i]-T_old[i])/(dt*(p.ep_t+p.rho_b*alfa[i]))

        C_new=C_old+(np.dot(A_cz,C_old)+B_cz)*dt
        C_new[0]=c_ent                                         #<-- CAMBIO: antes 0.15
        C_old=C_new.copy()
        T_old=T_new.copy()                                     #<-- CAMBIO: se actualiza al final

        t+=dt

        #Variables de salida: T máxima y primer instante con c_salida/c_entrada >= 5 %
        T_max=max(T_max,T_new.max())
        if np.isnan(t_rup) and C_new[-1]/C_new[0]>=0.05:
            t_rup=t

    res_t.append(t_rup/60)
    res_T.append(T_max)
    print(f"n_z = {n_z:4d} (dz = {1000*dz:5.1f} mm): t_ruptura = {t_rup/60:.3f} min, T_max = {T_max:.2f} K")
#------------------------------------------------------------------------------
#Tabla de independencia de grilla
print("\n n_z   dz[mm]   t_ruptura[min]  cambio[%]   T_max[K]  cambio[%]")
for k in range(len(mallas)):
    if k<len(mallas)-1:
        ct=100*abs(res_t[k]-res_t[k+1])/abs(res_t[k+1])
        cT=100*abs(res_T[k]-res_T[k+1])/abs(res_T[k+1])
        print(f"{mallas[k]:4d}  {1000*p.L/mallas[k]:6.1f}   {res_t[k]:12.3f}  {ct:9.3f}   {res_T[k]:8.2f}  {cT:9.3f}")
    else:
        print(f"{mallas[k]:4d}  {1000*p.L/mallas[k]:6.1f}   {res_t[k]:12.3f}  {'-':>9s}   {res_T[k]:8.2f}  {'-':>9s}")

#------------------------------------------------------------------------------
#Gráfico para informe y README
cambio_t=[100*abs(res_t[k]-res_t[k+1])/abs(res_t[k+1]) for k in range(len(mallas)-1)]
cambio_T=[100*abs(res_T[k]-res_T[k+1])/abs(res_T[k+1]) for k in range(len(mallas)-1)]

fig,ax=plt.subplots(1,2,figsize=[10,4])
ax[0].plot(mallas,res_t,'o-')
ax[0].set_xscale('log'); ax[0].minorticks_off()
ax[0].set_xticks(mallas); ax[0].set_xticklabels([str(n) for n in mallas])
ax[0].set_xlabel('n_z (intervalos)'); ax[0].set_ylabel('Tiempo de ruptura [min]')
ax[0].set_title('Variable de salida vs malla')

ax[1].plot(mallas[:-1],cambio_t,'o-',label='tiempo de ruptura')
ax[1].plot(mallas[:-1],cambio_T,'s-',label='T máxima')
ax[1].axhline(criterio,color='gray',ls='--',label=f'criterio {criterio} %')
ax[1].set_xscale('log'); ax[1].minorticks_off()
ax[1].set_xticks(mallas[:-1]); ax[1].set_xticklabels([str(n) for n in mallas[:-1]])
ax[1].set_xlabel('n_z (intervalos)'); ax[1].set_ylabel('Cambio vs malla 2·n_z [%]')
ax[1].set_title('Convergencia'); ax[1].legend()
plt.tight_layout()
plt.savefig('independencia_grilla.png',dpi=200)
plt.show()