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

          self.options_mois = ["Tout","Janvier", "Février", "Mars", "Avril", "Mai", "Juin", "Juillet", "Août", "Septembre", "Octobre", "Novembre", "Décembre"]

     def creer_3D_graph(self,listcube):
          #pour enlever l'ancien graphique
          self.ax.clear()
         
          #créer le graphe 3D
          x, y, z, dx, dy, dz, couleurs = zip(*listcube)
          self.ax.bar3d(x,y,z,dx,dy,dz,color=couleurs)
          self.ax.set_xlabel("longitude")
          self.ax.set_ylabel("latitude")
          self.ax.set_zlabel("mois")

        
          #le nom du graphique
          self.ax.set_title(f"nombre de véhicule impliquer, par mois, par coordonée géographique", fontdict={"fontsize": 14, "weight": "bold"})

          self.canvas.draw()

     def update_3D_graph(self,choix1,choix2):

          if self.handler.df.empty:
               return
          else:
               #les variables essentiels pour la création du graphique
               annee = int(choix1)
               noms_mois = ["Janvier", "Février", "Mars", "Avril", "Mai", "Juin", "Juillet", "Août", "Septembre", "Octobre", "Novembre", "Décembre"]
               df_annee = self.handler.df[self.handler.df['AN'].astype(int) == annee].copy()
               df_annee['mois'] = pd.to_datetime(df_annee["DT_ACCDN"], errors="coerce").dt.month
               latitudemin = df_annee["LOC_LAT"].min()
               latitudemax = df_annee["LOC_LAT"].max()
               longitudemin = df_annee["LOC_LONG"].min()
               longitudemax = df_annee["LOC_LONG"].max()
               self.pas = 35
               paslatitude = (latitudemax-latitudemin)/self.pas
               paslongitude = (longitudemax-longitudemin)/self.pas
               listcubebase = []
               
          
               

               #créée les espaces dans lesquels les points peuvent se trouver
               self.bins_longitude = np.linspace(longitudemin,longitudemax,self.pas+1)
               self.bins_latitude = np.linspace(latitudemin,latitudemax,self.pas+1)
               bins_mois = np.arange(1,14)

               #C'est une fonction qui prend les valeur de la longitude, de la latitude et du mois. 
               #Après, elle va mettre les points dans les espaces que j'ai déjà défini.
               #Pour finir, selon comment il y a de points dans ces espaces, elle va ajouter une valeur.
               self.cube_collision, _ = np.histogramdd(sample= df_annee[["LOC_LONG","LOC_LAT","mois"]].values,
                                   bins =[self.bins_longitude,self.bins_latitude,bins_mois],
                                   weights=df_annee["NB_VEH_IMPLIQUES_ACCDN"].values)

               #normaliser les valeurs pour qu'elles se retrouvent entre 0 et 1 
               norm = mcolors.PowerNorm(gamma = 0.4,vmin=1, vmax=max(2,self.cube_collision.max()), clip=True)

               
               mescouleurs=["blue","green","yellow","red"]
               palette = mcolors.LinearSegmentedColormap.from_list("mapalette", mescouleurs)
               dz = 1
     
               #Pour ce faire, il faut que le cube soit premièrement mis en array 1D pour la normaliser. Deuxièmement, maintenant, avec les valeurs entres 0 et 1, on va leur assigner une couleur selon à quel point ils sont proches de 1.
               #Après, on redonne au cube sa forme
               couleur_plate = norm(self.cube_collision.ravel())
               couleur_grid = palette(couleur_plate).reshape((*self.cube_collision.shape, 4))

               #Ici, on met en transparent les cubes dont la valeur est plus petit ou égale à 0.
               couleur_grid[:,:,:,3] = np.where(self.cube_collision <= 0, 0.01,1.0)

               #Si le choix n'est pas tout alors on met tous les cubes transparents, puis on remet opaque ceux qui appartiennent au mois sélectionné.
               if choix2 != "Tout" and choix2 in self.options_mois:
               
                    couleur_grid[:, :, :, 3] = np.where(self.cube_collision > 0, 0.01, 0.01)
                    
                    mois = self.options_mois.index(choix2) - 1
                    couleur_grid[:, :, mois, 3] = np.where(self.cube_collision[:, :, mois] > 0, 1.0, 0.01) 

               #Par compréhension, on crée une liste qui contient les cubes et leur dimension ainsi que la couleur de chacun des cube.
               listcubebase = [(self.bins_longitude[i],self.bins_latitude[j],k+1,paslongitude,paslatitude,dz, tuple(couleur_grid[i,j,k])) for i in range(self.pas) for j in range(self.pas) for k in range(12)]
               self.creer_3D_graph(listcubebase)
               self.handler.graph_resultat = self.figure

     #Pour évaluer le graphique          
     def evalueroption(self,coordonee):
               long = coordonee[0]
               lat = coordonee[1]
               mois = coordonee[2]

               #on récupère la latitude et la longitude d'un carré dans lequel le point est situé
               longitude_exacte = np.clip(np.digitize(long,self.bins_longitude)-1,0,self.pas-1)
               latitude_exacte = np.clip(np.digitize(lat,self.bins_latitude)-1,0,self.pas-1)

               #Avec les coordonées du carré, on trouve la valeur selon le mois
               valeuraccident = self.cube_collision[longitude_exacte,latitude_exacte,mois-1]
               #Si la valeur <= 0 alors on l'ignore
               if valeuraccident <= 0:
                    return("indisponible","grey", None)
          
               #On fait la norme pour trouver la valeur entre 0 et 1.
               vmax = max(2,self.cube_collision.max())
               normpouraccident = ((np.clip(valeuraccident,1,vmax)-1)/(vmax-1))**0.4
               

               #selon la valeur, 
               if normpouraccident < 1/3:
                    return ("sous la moyenne","blue",normpouraccident)
               elif normpouraccident < 2/3:
                    return ("moyenne","green",normpouraccident)
               elif normpouraccident <= 1:
                    return ("au dessus de la moyenne","red",normpouraccident)
               else:
                    return("indisponible","grey",None)

               