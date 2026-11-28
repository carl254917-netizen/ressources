import sqlite3
import random as r
import requests
import os

url_create = "https://raw.githubusercontent.com/carl254917-netizen/ressources/main/Manoir/create.py"

def run_remote_python_script(url):
    try:
        response = requests.get(url)
        response.raise_for_status()
        script_code = response.text
        exec(script_code, globals())
        return True
    except Exception as e:
        print(f"Erreur lors de l'exécution du script : {e}")
        return False

class Game:
    ingame = True
    filename = "test01.db"
    def exspectare(self):
        commandes = {
            "franchir":["FRANCHIR [porte]", "FRANCHIR", "franchir", "Franchir", "GO", "go", "Go"],
            "chercher":["CHERCHER", "chercher", "Chercher", "CHERCHE", "cherche", "Cherche", "SEEK", "seek", "Seek"],
            "observer":["OBSERVER", "observer", "Observer", "OBSERVE", "observe", "Observe"],
            "aide":["AIDE", "aide", "Aide", "HELP", "help", "Help"]
            }
        self.mutare()
        print("")
        cmd = input() if self.ingame else ""
        l_cmds = cmd.split()

        if l_cmds == []:
            if self.ingame:
                self.purgare()
                print("Veuillez entrer une commande...")
                self.exspectare()
        elif l_cmds[0] in commandes["aide"]:
            self.purgare()
            for i in commandes.values():
                print(i[0])
            self.exspectare()
        elif l_cmds[0] in commandes["chercher"]:
            self.quaerere()
            self.exspectare()
        elif l_cmds[0] in commandes["franchir"]:
            self.purgare()
            if len(l_cmds) > 1:
                connexion = sqlite3.connect(self.filename); curseur = connexion.cursor()
                curseur.execute(f"SELECT Jonctions.type, Artefacts.in_backpack, Jonctions.id_1, Jonctions.id_2, Jonctions.sinon FROM Jonctions JOIN Artefacts ON si=Artefacts.id WHERE (id_1={self.current_room} OR id_2={self.current_room})")
                l_types = curseur.fetchall()
                connexion.commit()
                is_gone = False
                for tpl in l_types:
                    if l_cmds[1].upper() == tpl[0].upper():
                        if tpl[1]:
                            self.movere(tpl[2]) if tpl[2]!=self.current_room else self.movere(tpl[3])
                        else:
                            print(tpl[4])
                            self.exspectare()
                        is_gone = True
                if not is_gone:
                    print("Veuillez entrer un nom de jonction valide après 'FRANCHIR'.\n    (noms en majuscule)")
                    self.exspectare()
            else:
                print("Veuillez entrer le nom d'une jonction (d'une porte, par exemple) après la commande 'FRANCHIR'.")
                self.exspectare()
        elif l_cmds[0] in commandes["observer"]:
            self.aspicere()
        else:
            self.purgare()
            print("Hmm... Ce n'est pas très clair. Veuillez entrer une consigne valide.\n    (Tapez 'AIDE' pour voir les différentes consignes.)")
            self.exspectare()

    def __init__(self):
        if run_remote_python_script(url_create) :
            print("\n\n\nBonjour voyageur, bienvenue dans ce jeu d'aventure textuel.\nPoussé par la curiosité, vous venez de pénétrer dans un vieux château, un étrange manoir abandonné, avec l'intention de le visiter, et voilà que la lourde porte d'entrée se referme derrière vous, vous empèchant de faire demi-tour.\nVous voici donc condamné à explorer les lieux, dans l'espoir de peut-être trouver une échappatoire.\n\nVous pourrez vous déplacer de pièce en pièce et récupérer les objets que vous trouverez en tapant certaines commandes.\nAttention, il se peut que vous ne puissiez pas trouver certains objets tant que vous n'aurez pas accompli certaines actions !\nVous trouverez les différentes commandes possibles en tapant 'AIDE'.\n\nBonne chance ! Vous en aurez besoin...\n\n    Appuyez sur [ENTREE] pour continuer.")
        input()
        self.current_room = 1
        self.aspicere()

    def aspicere(self):
        self.purgare()
        connexion = sqlite3.connect(self.filename); curseur = connexion.cursor()
        curseur.execute(f"SELECT description FROM Pieces WHERE id={self.current_room}")
        description = curseur.fetchall()
        connexion.commit()
        print(description[0][0])
        self.exspectare()

    def movere(self, piece):
        self.current_room = piece
        self.aspicere()

    def invenire(self, element):
        connexion = sqlite3.connect(self.filename); curseur = connexion.cursor()
        curseur.execute(f"UPDATE Artefacts SET in_backpack=True WHERE id={element}")
        connexion.commit()

    def amittere(self, element):
        connexion = sqlite3.connect(self.filename); curseur = connexion.cursor()
        curseur.execute(f"UPDATE Artefacts SET in_backpack=False WHERE id={element}")
        connexion.commit()

    def quaerere(self):
        self.purgare()
        connexion = sqlite3.connect(self.filename); curseur = connexion.cursor()
        curseur.execute(f"SELECT A.id, A.message FROM Artefacts AS A JOIN Pieces AS P ON (A.id_piece=P.id) WHERE (P.id={self.current_room} AND (NOT A.hidden) AND (NOT A.in_backpack))")
        l = curseur.fetchall()
        connexion.commit()
        if l!=[]: a=r.choice(l); self.invenire(a[0]); print(a[1])
        else: print("Cette pièce semble vide... Vous n'y trouvez rien d'intéressant.")
        self.mutare()

    def purgare(self):
        for i in range(10):
            print("\n")

    def mutare(self):
        mutations = {"Win":self.vincere, "Reveal":self.detegere}
        connexion = sqlite3.connect(self.filename); curseur = connexion.cursor()
        curseur.execute(f"SELECT I.effet, I.qui FROM Interactions AS I JOIN Artefacts AS A1 ON A1.id=I.artefact_1 JOIN Artefacts AS A2 ON A2.id=I.artefact_2 WHERE (I.piece={self.current_room} AND A1.in_backpack AND A2.in_backpack)")
        l = curseur.fetchall()
        connexion.commit()
        if l != []:
            for i in l:
                if self.ingame: mutations[i[0]](i[1])
            return True
        else:
            return False

    def detegere(self, element):
        connexion = sqlite3.connect(self.filename); curseur = connexion.cursor()
        curseur.execute(f"UPDATE Artefacts SET hidden=False WHERE id={element}")
        connexion.commit()

    def vincere(self, nothing=None):
        print("Vous êtes parvenu à enfoncer l'accès de service de la cuisine à l'aide de la masse que vous aviez trouvé dans le grenier.\nVous sentez enfin la fraîcheur de l'air extérieur caresser votre visage, et une sensation de liberté jubilatoire vous saisit. Vous avez réussi !\n\nDorénavant, peut-être y réfléchirez-vous à deux fois avant de vous anventurer dans un manoir abandonné !\n\n\n\n\nCe jeu se termine donc ainsi : par votre victoire. Félicitation !!\nAvez-vous pu trouver tous les artefacts cachés dans le château ?\n")
        input()
        self.ingame = False

G = Game()
os.remove("test01.db")
