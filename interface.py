from tkinter import *
from projet_ia import *


class Interface:
    def __init__(self):
        self.__root = Tk()
        self.__root.title("Messagerie")
        self.__root.geometry("500x400")

        self.__cadre_envoi = Frame(self.__root)
        self.__cadre_envoi.pack(side="bottom", pady=10, padx=10, fill="x")

        self.__saisie = Entry(self.__cadre_envoi, font=("Arial", 12))
        self.__saisie.pack(side="left", fill="x", expand=True, padx=(0, 10))
        self.__saisie.focus()
        self.__saisie.bind("<Return>", lambda event: [self.__envoyer(), self.__historique.config(state="normal"), self.__historique.insert("end", f"IA : {poser_question(self.__saisie.get().strip())}\n\n"), self.__historique.see("end"), self.__historique.config(state="disabled"), self.__saisie.delete(0, "end")])

        self.__bouton = Button(self.__cadre_envoi, text="Envoyer", command=lambda: [self.__envoyer(), self.__historique.config(state="normal"), self.__historique.insert("end", f"IA : {poser_question(self.__saisie.get().strip())}\n\n"), self.__historique.see("end"), self.__historique.config(state="disabled"), self.__saisie.delete(0, "end")])
        self.__bouton.pack(side="right")

        # 2. On place ENSUITE l'historique qui prend tout l'espace restant au-dessus
        self.__historique = Text(self.__root, font=("Arial", 11), state="disabled", bg="#f4f4f4", height=10)
        self.__historique.pack(pady=(10, 0), padx=10, fill="both", expand=True)

        self.__root.mainloop()

    def __envoyer(self, event=None):
        message = self.__saisie.get().strip()

        if message != "":
            self.__historique.config(state="normal")
            self.__historique.insert("end", f"Moi : {message}\n\n")
            self.__historique.see("end")
            self.__historique.config(state="disabled")


if __name__ == "__main__":
    app = Interface()
