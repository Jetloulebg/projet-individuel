import customtkinter as ctk
import pandas as pd
import numpy as np
import matplotlib.colors as mcolors
import matplotlib.pyplot as plt

from matplotlib.figure import Figure
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg

class graph_3D_maker(ctk.CTkFrame):
    def __init__(self, master, handler):
            super().__init__(master)

            # Création de la figure
            self.figure = Figure(figsize=(7, 4))
            
            # Création des axes du graphique
            self.ax = self.figure.add_subplot(111,projection ="3d")
            
            # Intégration du graphique dans CustomTkinter
            self.canvas = FigureCanvasTkAgg(self.figure, master=self)
            self.canvas.get_tk_widget().pack(fill="both", expand=True)
            
            # DataHandler
            self.handler = handler
            self.graphe_df = pd.DataFrame()

    def creer_3D_graph(self,listcube):
         #pour enlever l'ancien graphique
        self.ax.clear()
         
        #créer le graphe 3D
        x, y, z, dx, dy, dz, couleurs = zip(*listcube)
        self.ax.bar3d(x,y,z,dx,dy,dz,color=couleurs)
       # ,edgecolor = "black"
        self.ax.set_xlabel("longitude")
        self.ax.set_ylabel("latitude")
        self.ax.set_zlabel("nombre_de_victime")

        
        #le nom du graphique
        self.ax.set_title(f"pour tester", fontdict={"fontsize": 14, "weight": "bold"})

        self.canvas.draw()

    def update_3D_graph(self,choix1,choix2):

     if self.handler.df.empty:
          return
     else:
          annee = int(choix1)
          noms_mois = ["Janvier", "Février", "Mars", "Avril", "Mai", "Juin", "Juillet", "Août", "Septembre", "Octobre", "Novembre", "Décembre"]
          df_annee = self.handler.df[self.handler.df['AN'].astype(int) == annee].copy()
          df_annee['mois'] = pd.to_datetime(df_annee["DT_ACCDN"], errors="coerce").dt.month
          latitudemin = df_annee["LOC_LAT"].min()
          latitudemax = df_annee["LOC_LAT"].max()
          longitudemin = df_annee["LOC_LONG"].min()
          longitudemax = df_annee["LOC_LONG"].max()
          pas = 50
          paslatitude = (latitudemax-latitudemin)/pas
          paslongitude = (longitudemax-longitudemin)/pas
          listcubebase = []
          filtrepasaccident = df_annee[df_annee["NB_VEH_IMPLIQUES_ACCDN"]>0]
          totalcollisionmoyenne = filtrepasaccident["NB_VEH_IMPLIQUES_ACCDN"].mean()
          


          bins_longitude = np.linspace(longitudemin,longitudemax,pas+1)
          bins_latitude = np.linspace(latitudemin,latitudemax,pas+1)
          bins_mois = np.arange(1,14)
          cube_collision, _ = np.histogramdd(sample= df_annee[["LOC_LONG","LOC_LAT","mois"]].values,
                                bins =[bins_longitude,bins_latitude,bins_mois],
                                weights=df_annee["NB_VEH_IMPLIQUES_ACCDN"].values)
          norm = mcolors.PowerNorm(gamma = 0.4,vmin=1, vmax=max(2,cube_collision.max()), clip=True)
          #totalcollisionmoyenne * 2
          mescouleurs=["blue","green","yellow","red"]
          #"green","yellow","orange",
          palette = mcolors.LinearSegmentedColormap.from_list("ma_palette", mescouleurs)
          dz = 1
          couleur_plate = norm(cube_collision.ravel())
          couleur_grid = palette(couleur_plate).reshape((*cube_collision.shape, 4))
          couleur_grid[:,:,:,3] = np.where(cube_collision <= 0, 0.01,1.0)
          listcubebase = [(bins_longitude[i],bins_latitude[j],k+1,paslongitude,paslatitude,dz, tuple(couleur_grid[i,j,k])) for i in range(pas) for j in range(pas) for k in range(12)]
          self.creer_3D_graph(listcubebase)
          self.handler.graph_resultat = self.figure
          """
          for k in range(1,13):
               for i in range(pas):
                    for j in range(pas):
                         masquesecteur = df_annee[(df_annee["LOC_LAT"] >= latitudemin + ((j)*paslatitude))  
                                   & (df_annee["LOC_LAT"] < latitudemin + ((j+1)*paslatitude)) 
                                   & (df_annee["LOC_LONG"] >= longitudemin+((i)*paslongitude)) 
                                   & (df_annee["LOC_LONG"] < longitudemin + ((i+1)*paslongitude))
                                   & (df_annee["mois"] == k)]

                         totalcollision = masquesecteur["NB_VEH_IMPLIQUES_ACCDN"].sum()
                         if totalcollision <= 0:

                              r, g, b, _ = palette(norm(totalcollision))
                              rgba = (r,g,b,0.1)
                         else:   
                              r, g, b, _ = palette(norm(totalcollision)) 
                              rgba = (r,g,b,1)
                         
                         

                         listcubebase.append((longitudemin+((i)*paslongitude),
                                             latitudemin+((j)*paslatitude),
                                             k,
                                             paslongitude,
                                             paslatitude,
                                             dz,
                                             rgba))

               self.creer_3D_graph(listcubebase)
               self.handler.graph_resultat = self.figure

       """