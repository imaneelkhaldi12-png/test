import numpy as np
import matplotlib.pyplot as plt

# paramètres
L = 1.5
alpha = 2e-5
T1 = 400
T2 = 300
T0 = 293

Nx = 100
Ny = 100

dx = L/(Nx-1)
dy = dx

dt = 1

time_total = 2*3600
nt = int(time_total/dt)

r = alpha*dt/dx**2

# grille
T = np.ones((Nx,Ny))*T0

# conditions limites
T[0,:] = T2
T[-1,:] = T2
T[:,0] = T1
T[:,-1] = T1

# boucle temporelle
for n in range(nt):

    Tn = T.copy()

    for i in range(1,Nx-1):
        for j in range(1,Ny-1):

            T[i,j] = Tn[i,j] + r*(
                Tn[i+1,j] + Tn[i-1,j] +
                Tn[i,j+1] + Tn[i,j-1] -
                4*Tn[i,j]
            )

    # conditions limites
    T[0,:] = T2
    T[-1,:] = T2
    T[:,0] = T1
    T[:,-1] = T1

    # affichage toutes les 10 min
    if n%(600)==0:

        plt.imshow(T,cmap="hot")
        plt.colorbar()
        plt.title(f"temps = {n*dt/60:.1f} min")
        plt.show()