import customtkinter as ctk
import tkinter as tk

from graphes.graph_3D_maker import graph_3D_maker

class graphe_3D(ctk.CTkFrame):
    def __init__(self, master, handler, **kwargs):
        super().__init__(master, **kwargs)
        # DataHandler
        self.handler = handler

        self.creer_page_3D()

    def creer_page_3D(self):
        self.graph_3D = graph_3D_maker(self, self.handler)
        self.graph_3D.place(relx=0.6, rely=0.35, anchor="center", relwidth=0.75, relheight=0.7)

        options_annees = []
        if  self.handler.df.empty:
            options_annees = ["0"]
        else: 
            annee_min = int(self.handler.df['AN'].min())
            annee_max = int(self.handler.df['AN'].max())
            options_annees = [str(annee) for annee in range(annee_min, annee_max + 1)]
        
        self.selection_annees = tk.StringVar(value = options_annees[0])
        self.menuDeroulantGraphique = ctk.CTkOptionMenu(self, variable=self.selection_annees, values=options_annees, command=lambda val:self.graph_3D.update_3D_graph(self.selection_annees.get(),0), font=("Arial", 13), corner_radius=8, height=36)
        self.menuDeroulantGraphique.place(relx=0.025, rely=0.09, anchor="nw", relwidth=0.2)

    def actualiser_page(self):
        if not self.handler.df.empty:
            annee_min = int(self.handler.df['AN'].min())
            annee_max = int(self.handler.df['AN'].max())
            options_annees = [str(annee) for annee in range(annee_min, annee_max + 1)]
            
            # Met à jour la liste et sélectionne la première année
            self.menuDeroulantGraphique.configure(values=options_annees)
            self.selection_annees.set(options_annees[0])
            
            # Dessine automatiquement le graphique pour la première année
            self.graph_3D.update_3D_graph(options_annees[0], 0)