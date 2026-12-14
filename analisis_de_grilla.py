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
res_t50=[]                         #tiempo de ruptura de cada malla [min]
res_t5=[]                         #temperatura máxima de cada malla [K]

#------------------------------------------------------------------------------
#Definicion de ecuaciones (igual que en main.py)

def b(T):
    return p.k3*np.exp(p.k4/T)

def dq_dc(c,T):
    return p.q_s*b(T)*p.R*T/(1+b(T)*p.R*T*c)**2

def dq_dT(c,T):
    return p.q_s*b(T)*p.R*c/(1+b(T)*p.R*T*c)**2*(1-p.k4/T)

for n_z in mallas:
    #================== CÓDIGO DEL MAIN ==================
    dt=0.1

    z=np.linspace(0,p.L,n_z+1)
    cz=np.zeros(n_z+1)
    dz=p.L/(n_z)
    B_cz=np.zeros(n_z+1)
    Tz=np.zeros(n_z+1)
    B_Tz=np.zeros(n_z+1)

    A_cz=np.zeros([n_z + 1, n_z + 1])
    C_old=np.zeros(n_z+1)

    a=p.u*p.C_in*p.c_g
    A_Tz=np.zeros([n_z + 1, n_z + 1])
    T_old=np.ones(n_z+1)*p.T_w

    t=0
    t_f=20*60
    C_old=np.copy(cz)

    t_sal=[]                     #tiempos [s]
    c_sal=[]                     #concentración de salida [mol/m3]

    while t<t_f:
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

            B_cz[i]=p.rho_b*dq_dT(C_old[i],T_old[i])*(T_new[i]-T_old[i])/(dt*(p.ep_t+p.rho_b*dq_dc(C_old[i],T_old[i])))

        cz[0]=p.C_in

        C_new=C_old+(np.dot(A_cz,C_old)+B_cz)*dt
        C_new[0]=0.15
        C_new[-1]=C_new[-2]
        C_old=C_new.copy()

        t+=dt

        #Variable de salida: concentración en z = L
        t_sal.append(t)
        c_sal.append(C_new[-1])
    #=====================================================

    t_sal=np.array(t_sal)
    rel=np.array(c_sal)/0.15
    t50=t_sal[np.argmax(rel>=0.50)]/60
    t5=t_sal[np.argmax(rel>=0.05)]/60
    res_t50.append(t50)
    res_t5.append(t5)
    print(f"n_z = {n_z:4d} (dz = {1000*dz:5.1f} mm): t_50 = {t50:.3f} min, t_5 = {t5:.3f} min")

#------------------------------------------------------------------------------
#Tabla de independencia de grilla
print("\n n_z   dz[mm]   t_50[min]  cambio vs 2n_z [%]")
cambio=[]
for k in range(len(mallas)):
    if k<len(mallas)-1:
        ct=100*abs(res_t50[k]-res_t50[k+1])/abs(res_t50[k+1])
        cambio.append(ct)
        print(f"{mallas[k]:4d}  {1000*p.L/mallas[k]:6.1f}   {res_t50[k]:9.3f}   {ct:9.2f}")
    else:
        print(f"{mallas[k]:4d}  {1000*p.L/mallas[k]:6.1f}   {res_t50[k]:9.3f}   {'-':>9s}")

#------------------------------------------------------------------------------
#Gráfico para informe y README
fig,ax=plt.subplots(1,2,figsize=[10,4])
ax[0].plot(mallas,res_t50,'o-')
ax[0].set_xscale('log'); ax[0].minorticks_off()
ax[0].set_xticks(mallas); ax[0].set_xticklabels([str(n) for n in mallas])
ax[0].set_xlabel('n_z (intervalos)'); ax[0].set_ylabel('t_50 [min]')
ax[0].set_title('Variable de salida vs malla')

ax[1].plot(mallas[:-1],cambio,'o-')
ax[1].axhline(criterio,color='gray',ls='--',label=f'criterio {criterio} %')
ax[1].set_xscale('log'); ax[1].minorticks_off()
ax[1].set_xticks(mallas[:-1]); ax[1].set_xticklabels([str(n) for n in mallas[:-1]])
ax[1].set_xlabel('n_z (intervalos)'); ax[1].set_ylabel('Cambio de t_50 vs malla 2·n_z [%]')
ax[1].set_title('Convergencia'); ax[1].legend()
plt.tight_layout()
plt.savefig('independencia_grilla.png',dpi=200)
plt.show()