import customtkinter as ctk
import tkinter as tk

from tkinter import messagebox

from graphes.graph_3D_maker import graph_3D_maker

class graphe_3D(ctk.CTkFrame):
    def __init__(self, master, handler, **kwargs):
        super().__init__(master, **kwargs)
        # DataHandler
        self.handler = handler
        self.sauvegarde_evaluation = []

        self.creer_page_3D()

    def get_evaluation(self):
        return self.sauvegarde_evaluation

    #pour créer la page lorsque l'application se lance fois
    def creer_page_3D(self):
        #Cette fonction est pour créer le graphique.
        self.graph_3D = graph_3D_maker(self, self.handler)
        self.graph_3D.place(relx=0.65, rely=0.5, anchor="center", relwidth=0.72, relheight=0.75)

        #Si aucunes données est chargées,ceci sera tout le temps le cas, on met aucune donnée, mais si jamais il arriverait quelles sont déjà chargées on l'initialise normalement.
        if  self.handler.df.empty:
            options_annees = ["0"]
            options_mois = ["0"]

        else: 
            #pour créer l'option de l'année qui peut changer selon l'année minimum et maximum
            annee_min = int(self.handler.df['AN'].min())
            annee_max = int(self.handler.df['AN'].max())
            options_annees = [str(annee) for annee in range(annee_min, annee_max + 1)]
            #pour les choix pour les mois
            options_mois = ["Tout","Janvier", "Février", "Mars", "Avril", "Mai", "Juin", "Juillet", "Août", "Septembre", "Octobre", "Novembre", "Décembre"]
                    

        self.selection_annees = tk.StringVar(value = options_annees[0])
        self.selection_mois = tk.StringVar(value = options_mois[0])

        # menu déroulant pour l'année
        self.annee_label = ctk.CTkLabel(self, text="Année:", font=("Arial", 16, "bold"), text_color="black", fg_color="transparent")
        self.annee_label.place(relx=0.025, rely=0.05, anchor="center")
        self.menuDeroulantGraphique = ctk.CTkOptionMenu(self, variable=self.selection_annees, values=options_annees, command=lambda val:self.graph_3D.update_3D_graph(self.selection_annees.get(),self.selection_mois.get()), font=("Arial", 13), corner_radius=8, height=36)
        self.menuDeroulantGraphique.place(relx=0.025, rely=0.12, anchor="nw", relwidth=0.2)

        #menu déroulant pour le mois
        self.mois_label = ctk.CTkLabel(self, text="Mois:", font=("Arial", 16, "bold"), text_color="black", fg_color="transparent")
        self.mois_label.place(relx=0.025, rely=0.25, anchor="center")
        self.menuDeroulantGraphique2 = ctk.CTkOptionMenu(self, variable=self.selection_mois, values=options_mois, command=lambda val:self.graph_3D.update_3D_graph(self.selection_annees.get(),self.selection_mois.get()), font=("Arial", 13), corner_radius=8, height=36)
        self.menuDeroulantGraphique2.place(relx=0.025, rely=0.32, anchor="nw", relwidth=0.2)

        #bouton pour évaluer le risque
        self.bouttonevaluer = ctk.CTkButton(self, text="Évaluer", command=self.evaluer,font=("Arial", 13), corner_radius=8, height=36)
        self.bouttonevaluer.place(relx=0.025, rely=0.40, anchor="nw", relwidth=0.2)

        #Pour afficher le résultat de l'évaluation du risque    
        self.frame_evaluer = ctk.CTkFrame(self, width= 500, height=100, fg_color="grey", border_width=1, border_color="black", corner_radius=12)
        self.frame_evaluer.place(relx=0.65, rely=0.05, anchor="n", relwidth=0.2)
        self.frame_evaluer.pack_propagate(False)
        self.label_evaluer = ctk.CTkLabel(self.frame_evaluer, text="rien pour l'instant",font=("Arial", 22),text_color="black",corner_radius=8, height=36, wraplength= 450)
        self.label_evaluer.place(relx=0.5, rely=0.5, anchor="center")

        
    #pour actualiser la page à chaque fois que les paramètres changes
    def actualiser_page(self):
        if not self.handler.df.empty:
            #pour créer l'option de l'année qui peut changer selon l'année minimum et maximum
            annee_min = int(self.handler.df['AN'].min())
            annee_max = int(self.handler.df['AN'].max())
            options_annees = [str(annee) for annee in range(annee_min, annee_max + 1)]

            #pour les choix pour les mois
            options_mois = ["Tout", "Janvier", "Février", "Mars", "Avril", "Mai", "Juin","Juillet", "Août", "Septembre", "Octobre", "Novembre", "Décembre"]

            #pour mettre les options
            self.menuDeroulantGraphique.configure(values=options_annees)
            self.menuDeroulantGraphique2.configure(values=options_mois)

            #pour mettre les options à l'option zéro
            self.selection_annees.set(next(iter(options_annees)))
            self.selection_mois.set(next(iter(options_mois)))

            #pour mettre à jour le graphique
            self.graph_3D.update_3D_graph(self.selection_annees.get(), self.selection_mois.get())

    def evaluer(self):
        
        #pour créer une nouvelle fenêtre pour entrer les coordonées ainsi que le mois pour évaluer le risque
        if not self.handler.df.empty:
            self.window_eval = ctk.CTkToplevel(self)
            self.window_eval.title("évaluation")
            self.window_eval.geometry("400x300")
            self.window_eval.grab_set()

        self.long_label = ctk.CTkLabel(self.window_eval, text="Longitude:", font=("Arial",12,"bold"), text_color="black")
        self.long_label.grid(row=1,column=0,padx=20,pady=20,sticky = "w")
        self.entryx = ctk.CTkEntry(self.window_eval,placeholder_text="coordonée en X")
        self.entryx.grid(row=1,column=1,padx = 20,pady=(10,20), sticky= "w")

        self.lati_label = ctk.CTkLabel(self.window_eval, text="Latitude:", font=("Arial",12,"bold"), text_color="black")
        self.lati_label.grid(row=2,column=0,padx=20,pady=20,sticky = "w")
        self.entryy = ctk.CTkEntry(self.window_eval,placeholder_text="coordonée en Y")
        self.entryy.grid(row=2,column=1,padx = 20,pady=(10,20), sticky= "w")

        self.mois_label = ctk.CTkLabel(self.window_eval, text="Mois:", font=("Arial",12,"bold"), text_color="black")
        self.mois_label.grid(row=3,column=0,padx=20,pady=20,sticky = "w")
        self.entrymois = ctk.CTkEntry(self.window_eval,placeholder_text="mois")
        self.entrymois.grid(row=3,column=1,padx = 20,pady=(10,20), sticky= "w")
       
        #gérer lorsque la personne appuie sur le boutton évaluer
        def quitter():
            try:
                #accède à la longitude, latitude et le mois qui à été saisie
                x = float(self.entryx.get())
                y = float(self.entryy.get())
                mois = int(self.entrymois.get())

                #évalue les données qui on été saisies et récupère le texte qui sera affiché et la couleur de la boîte
                texte, couleur, valeur_norme = self.graph_3D.evalueroption((x,y,mois))
                self.label_evaluer.configure(text = texte)
                self.frame_evaluer.configure(fg_color= couleur)
                self.window_eval.destroy()

                # On prend ce que l'utilisateur a entré pour le mettre dans une liste pour, après, pouvoir l'enregistrer plus tard.
                moisliste = ["Tout", "Janvier", "Février", "Mars", "Avril", "Mai", "Juin","Juillet", "Août", "Septembre", "Octobre", "Novembre", "Décembre"]
                listevaleur = [texte, valeur_norme, x, y, moisliste[mois], self.selection_annees.get()]
                self.sauvegarde_evaluation.append(listevaleur)
            except ValueError:

                # si les données ne fonctonne pas on affiche une boîte d'alerte pour informer l'utilisateur qu'il y a une erreur
                self.label_evaluer.configure(text = "erreur lors de la saisie")
                self.frame_evaluer.configure(fg_color = "grey")
                self.window_eval.destroy()
                messagebox.showwarning("Alert","erreur lors de la saisie")

        self.evalboutton = ctk.CTkButton(self.window_eval,text="Évaluer",command=quitter)
        self.evalboutton.grid(row=4,column=0,padx = 20,pady=(10,20), sticky= "w")


        

