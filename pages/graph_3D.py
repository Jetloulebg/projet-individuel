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

        options_annees = ["2012","2013","2014","2015","2016","2017","2018","2019","2020","2021"]
        self.selection_annees = tk.StringVar(value = options_annees[0])
        menuDeroulantGraphique = ctk.CTkOptionMenu(self, variable=self.selection_annees, values=options_annees, command=lambda val:self.graph_3D.update_3D_graph(self.selection_annees.get(),0), font=("Arial", 13), corner_radius=8, height=36)
        menuDeroulantGraphique.place(relx=0.025, rely=0.09, anchor="nw", relwidth=0.2)