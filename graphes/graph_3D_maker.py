import customtkinter as ctk
import pandas as pd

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

        annee = int(choix1)
        noms_mois = ["Janvier", "Février", "Mars", "Avril", "Mai", "Juin", "Juillet", "Août", "Septembre", "Octobre", "Novembre", "Décembre"]
        df_annee = self.handler.df[self.handler.df['AN'].astype(int) == annee].copy()
        df_annee['mois'] = pd.to_datetime(df_annee["DT_ACCDN"], errors="coerce").dt.month
        latitudemin = df_annee["LOC_LAT"].min()
        latitudemax = df_annee["LOC_LAT"].max()
        longitudemin = df_annee["LOC_LONG"].min()
        longitudemax = df_annee["LOC_LONG"].max()
        pas = 100
        longeurlatitude = latitudemax-latitudemin
        longueurlongitude = longitudemax-longitudemin
        paslatitude = (latitudemax-latitudemin)/pas
        paslongitude = (longitudemax-longitudemin)/pas
        listcubebase = []
        z = 0
        dz = 1

        for i in range(pas):
             for j in range(pas):
                masquesecteur = df_annee[(df_annee["LOC_LAT"] >= latitudemin + ((j)*paslatitude))  
                         & (df_annee["LOC_LAT"] < latitudemin + ((j+1)*paslatitude)) 
                         & (df_annee["LOC_LONG"] >= longitudemin+((i)*paslongitude)) 
                         & (df_annee["LOC_LONG"] < longitudemin + ((i+1)*paslongitude))]

                totalcollision = masquesecteur["NB_VICTIMES_TOTAL"].sum()

                listcubebase.append((longitudemin+((i)*paslongitude),
                                     latitudemin+((j)*paslatitude),
                                     z,
                                     paslongitude,
                                     paslatitude,
                                     totalcollision,
                                     "green"))

        self.creer_3D_graph(listcubebase)
        self.handler.graph_resultat = self.figure


          