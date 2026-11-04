import sqlite3

connexion = sqlite3.connect("test01.db")

curseur = connexion.cursor()

curseur.execute("""
    CREATE TABLE IF NOT EXISTS Pieces (
        id INTEGER PRIMARY KEY,
        nom VARCHAR(20),
        description VARCHAR(100)
    )
""")

curseur.execute("""
    CREATE TABLE IF NOT EXISTS Artefacts (
        id INTEGER PRIMARY KEY,
        nom VARCHAR(20),
        hidden BOOL,
        in_backpack BOOL,
        id_piece INTEGER,
        message VARCHAR(100),
        FOREIGN KEY (id_piece) REFERENCES Pieces(id)
    )
""")

curseur.execute("""
    CREATE TABLE IF NOT EXISTS Jonctions (
        id_1 INTEGER,
        id_2 INTEGER,
        type VARCHAR(20),
        si INT,
        sinon VARCHAR(100),
        PRIMARY KEY (id_1, id_2),
        FOREIGN KEY (id_1) REFERENCES Pieces(id),
        FOREIGN KEY (id_2) REFERENCES Pieces(id),
        FOREIGN KEY (si) REFERENCES Artefacts(id)
    )
""")

curseur.execute("""
    CREATE TABLE IF NOT EXISTS Interactions (
        id INTEGER PRIMARY KEY,
        artefact_1 INTEGER,
        artefact_2 INTEGER,
        piece INTEGER,
        effet VARCHAR(20),
        qui INTEGER,
        FOREIGN KEY (artefact_1) REFERENCES Artefacts(id)
        FOREIGN KEY (artefact_2) REFERENCES Artefacts(id)
        FOREIGN KEY (piece) REFERENCES Pieces(id)
    )
""")

curseur.execute("DELETE FROM Jonctions")
curseur.execute("DELETE FROM Interactions")
curseur.execute("DELETE FROM Artefacts")
curseur.execute("DELETE FROM Pieces")

pieces = [
    (1, "Entree", "Vous vous tenez dans le hall d'entrée du manoir. Derrière vous se trouve la lourde porte d'entrée, close.\nSur votre gauche au mur un alignement de patères, devant vous une GRANDE_PORTE qui semble être le passage principal, et sur votre droite une PETITE_PORTE plus discrète."),
    (2, "Vestiaire", "Vous vous trouvez dans le vestiaire de l'entrée du château, pièce encombrée de penderies et de cintres. Il n'y a pas d'autres issues que la PETITE_PORTE par laquelle vous êtes entré."),
    (3, "Salon", "Vous êtes maintenant dans le grand salon, d'où partent de nombreux passages, où vous faites face à une large cheminée encadrée de deux fenêtres donnant plein sud.\nSur votre droite se trouve un PASSAGE vers la salle à manger, puis une PORTE_VITREE donnant sur un patio.\nDerrière vous se trouve une PORTE_CINTREE au pied d'un ESCALIER, dans l'angle, montant à l'étage.\nSur votre gauche, se trouve une PORTE en bois ancien, et près de l'escalier la GRANDE_PORTE par laquelle vous étiez arrivé."),
    (4, "Bibliotheque", "Autour de vous s'aligne et s'empile une quantité imposante de rayonnages de livres anciens.\nVous êtes manifestement dans la bibliothèque, qui semble être une pièce bien encombrée.\nLa seule issue est la PORTE par laquelle vous êtes entré."),
    (5, "Bureau", "Vous voilà dans le bureau, où les pâles rayons de lumière perçant à travers les fenêtres peinent à éclairer les murs lambrissés parsemés de vieux tableaux.\nÀ droite des fenêtres se trouve le large bureau éponyme de ce lieu, à gauche une PORTE_ETROITE, et en face la PORTE_CINTREE par laquelle vous êtes entré.\nAu sol, dans un coin, se trouve une trappe semblant mener à un SOUTERRAIN."),
    (6, "SdB RDC", "Vous êtes dans la salle de bain du rez-de-chaussé, pièce étroite et défraîchie comportant la PORTE_ETROITE pour seule issue."),
    (7, "Salle a manger", "Vous vous tenez dans la vaste salle à manger du château.\nDeux grands lustres pendent au-dessus d'une longue table entourée de nombreuses chaises.\nDans l'angle nord-est, une PORTE-FENETRE permet de franchir la baie-vitrée, menant au patio.\nUne PORTE_BATTANTE perce le mur la prolongeant, et un PASSAGE mène au salon à travers celui de droite.\nDans un angle, une discrète trappe semble mener à un SOUTERRAIN."),
    (8, "Cuisine", "Vous voici dans les cuisines du château, grande salle pleine de placards, de hottes et de fourneaux.\nUne grande PORTE_BATTANTE semble être l'accès principal à cette pièce, tandis que sur un côté, une petite PORTE plus discrète semble ne servir qu'occasionnellement."),
    (9, "Patio", "Autour de vous, la présence généreuse de végétation et l'abscence de toit vous l'indiquent clairement : vous vous trouvez dans le patio, dont une moitié des murs alentours est vitrée.\nUne PORTE-FENETRE mène vers une pièce à droite, tandis qu'une PORTE_VITREE mène à une autre à gauche.\nDerrière vous, une PORTE plus discrète se dessine à travers un mur.\nAu-dessus de votre tête, une sorte de pont de singe semble relier deux portes au premier étage."),
    (10, "Palier", "Vous voilà sur le palier du premier étage, d'où partent un ESCALIER vers le rez-de-chaussée, et un plus VIEIL_ESCALIER montant au second.\nEn parcourant cette étrange pièce à la forme biscornue, vous trouvez une PORTE_VERTE, une PORTE_JAUNE et une PORTE_BLEUE partant dans des directions différentes. Que souhaitez-vous faire ?"),
    (11, "Chambre 1", "Vous êtes dans une chambre, dont certains murs ont pour particularité d'être verts.\nIl y a aussi une PORTE_VERTE, et dans un recoin une petite porte semblant donner sur un PONT de singe."),
    (12, "Chambre 2", "Vous vous tenez dans une chambre, où un vieux papier peint jaune recouvre un mur sur deux.\nPour en sortir, vous trouvez seulement une PORTE_JAUNE, et dans un angle, une porte donnant sur l'étrange PONT de singe."),
    (13, "SdB 1er", "Vous voici dans une grande salle de bain vétuste dont la seule issue semble être la PORTE_BLEUE."),
    (14, "Buanderie", "Vous vous tenez dans une sombre pièce basse de plafond, devant avoir servi de combles et de buanderie.\nD'un côté, un VIEIL_ESCALIER redescend vers le palier du premier étage, une PORTE semble mener vers une autre pièce."),
    (15, "Grenier", "Vous voilà dans un obscur capharnaüm devant être le grenier de cet ancien manoir. Des montagnes d'objets insolites jonchent le sol en piles éparses.\nLa seule issue à cette pièce est la vieille PORTE par laquelle vous êtes entré."),
    (16, "Dehors", "")
]

curseur.executemany(
    "INSERT INTO Pieces (id, nom, description) VALUES (?, ?, ?)",
    pieces
)

artefacts = [
    (1,     "self_experience",  False,  True,           1,          ""),
    (2,     "clef_grenier",     True,   False,          5,          "Vous trouvez une vieille petite clef presque rouillée. Elle ouvre sûrement une des portes du château..."),
    (3,     "vieux_manuscrit",  False,  False,          4,          "Vous trouvez un vieux manuscrit dont les inscriptions effacées par le temps sont difficilement lisibles.\nVous vous demandez bien quelle utilité il peut avoir..."),
    (4,     "harnais",          False,  False,          2,          "Parmi les nombreux vieux manteaux qui traînent dans ce vestiaire un objet insolite attire votre attention : il s'agit d'une sorte de harnais.\nVous le prenez avec vous dans l'espoir qu'il vous soit utile."),
    (5,     "clef_jaune",       False,  False,          12,         "Sur la table de nuit, vous trouvez une clef au porte-clé jaune. Il s'agit sûrement de celle qui ouvre la porte jaune !"),
    (6,     "easter_egg",       True,   False,          8,          "Dans le frigidaire de la cuisine, vous trouvez un drôle d'œuf. Il s'agit d'un easter egg !\nIl ne sert à rien, mais il vous dit que ce jeu a été créé par K1 & Carl."),
    (7,     "lampe_torche",     False,  False,          11,         "Dans un recoin de la chambre, vous trouvez une lampe torche. Elle fonctionne encore ! Vous l'emportez ; dans ce sombre château, elle ne sera pas de trop..."),
    (8,     "bague_Cu-Ni",      False,  False,          6,          "Sur le rebord du lavabo, vous trouvez une bague en cupronickel sertie d'un morceau de verre rouge, imitation rubis.\nÇa ne doit pas valoir grand-chose..."),
    (9,     "dague_stiletto",   False,  False,          5,          "Par terre, au pied du fauteuil de bureau, vous trouvez une antique dague stiletto effilée. Peut-être un simple coupe-papier ?"),
    (10,    "des_roliste",      False,  False,          3,          "Sous une table basse, vous dénichez des dés de rôliste, aux géométries étranges."),
    (11,    "loupe",            False,  False,          5,          "Dans un coin du bureau, derrière une pile de vieux papiers, vous tombez sur une large loupe ronde au manche en ivoire.\nÇa pourra toujours servir..."),
    (12,    "pied_de_biche",    False,  False,          14,         "Derrière une vieille caisse en bois, vous dégottez un lourd pied-de-biche, semblant rouillé mais toujours efficace."),
    (13,    "bibelot_bronze",   False,  False,          3,          "Sur le rebord de la cheminée, vous tombez sur un étrange bibelot en bronze, dont l'utilité vous semble toute relative."),
    (14,    "pelle",            False,  False,          9,          "Au fond du jardin, ou plutôt du patio, vous récupérez une vieille pelle. Peut-être vous aidera-t-elle à sortir de ce château ?..."),
    (15,    "miroir",           False,  False,          13,         "Sur un meuble de cette salle de bain, vous dénichez un miroir à main en argent terni.\nPeut-être ne vous sera-t-il d'aucune utilité ⸮"),
    (16,    "échiquier",        False,  False,          3,          "Sur un guéridon du salon, vous repérez un superbe échiquier en marbe, au jeu hélas incomplet.\nLa dame blanche et un cavalier noir sont manquants, et le vieil échiquier ne compte plus que soixante-trois cases..."),
    (17,    "chapeau",          True,   False,          1,          "Suspendu à une patère plus haute que les autres, vous apercevez un vieux chapeau élimé.\nIl complètera à merveille votre tenue d'explorateur de vieux châteaux."),
    (18,    "chandelier",       False,  False,          7,          "Du milieu de la longue table de salle à manger, vous emportez un vieux chandelier en métal argenté.\nIl pourrait bien vous éclairer, ou vous défendre..."),
    (19,    "alumettes",        False,  False,          8,          "Dans un placard de la cuisine, vous vous procurez une petite boîte d'allumettes.\nÇa peut toujours servir."),
    (20,    "corde",            False,  False,          15,         "Vous apercevez un souple rouleau de corde suspendu à une poutre du grenier, que vous parvenez à décrocher en montant sur une caisse.\nLa corde semble assez résistante."),
    (21,    "carnet",           True,   False,          11,         "Dans un carton, sous le lit au draps verts, vous trouvez un vieux carnet dont les quelques pages encore lisibles semblent avoir été écrites par l'ancien occupant de cette chambre.\nVous n'y trouvez rien d'intéressant, à part, peut-être, la mention qu'il est déjà descendu de cette chambre en RAPPEL dans le patio."),
    (22,    "savon",            True,   False,          13,         "Au fond de la vieille baignoire, vous trouvez un gros bloc de savon anciennement parallélépipédique.\nVous vous demandez quelle utilité il pourra bien avoir..."),
    (23,    "masse",            True,   False,          15,         "Dans un recoin de l'obscur grenier, vous tombez sur une lourde masse de pompier ou de bûcheron au long manche en bois.\nIl y a vraiment de tout dans ce grenier..."),
    (24,    "heaume",           False,  False,          10,         "Sur un meuble grossier du palier, vous trouvez un heaume médiéval. Il est plein de toiles d'araignés !"),
    (25,    "plan",             True,   False,          4,          "Entre les pages jaunies d'un tome encyclopédique solitaire, vous mettez le doigt sur un ancien parchemin déliquescent semblant représenter une partie du plan architectural du château. Il y mentionne un accès de service condamné entre la cuisine et le jardin. Une note manuscrite nomme cet accès 'SORTIE'."),
    (26,    "piece",            True,   False,          7,          "Sous un haut buffet de salle à manger, vous apercevez une pièce de monnaie ancienne, à l'effigie de quelque roi oublié.\nVous ignorez pourquoi, mais vous sentez que vous allez peut-être enfin trouver une échappatoire à ce tortueux château."),
    (27,    "issue",            True,   False,          8,          "En fouillant les cuisines de fond en comble, vous finissez par découvrir comme une ancienne issue de service barrée d'un épais tasseau et cachée derrière un lourd garde-manger aux miteux grillages.\nIl s'agit sûrement de l'ancien accès de service dont parlait ce vieux plan parcheminé !"),
    (28,    "louche",           False,  False,          8,          "Par terre, sous un large pétrin, vous trouvez une grande louche cabossée. Vous la prenez, tout en doutant qu'elle vous serve.")
]

curseur.executemany(
    "INSERT INTO Artefacts (id, nom, hidden, in_backpack, id_piece, message) VALUES (?, ?, ?, ?, ?, ?)",
    artefacts
)

jonctions = [
    (1, 2, "PETITE_PORTE", 1, "..."),
    (1, 3, "GRANDE_PORTE", 1, "..."),
    (3, 4, "PORTE", 1, "..."),
    (3, 5, "PORTE_CINTREE", 1, "..."),
    (5, 6, "PORTE_ETROITE", 1, "..."),
    (5, 7, "SOUTERRAIN", 12, "Hélas, un énorme cadenas en fer condamné par la rouille verrouille l'accès à ce passage souterrain."),
    (3, 7, "PASSAGE", 1, "..."),
    (3, 9, "PORTE_VITREE", 1, "..."),
    (7, 9, "PORTE-FENETRE", 1, "..."),
    (7, 8, "PORTE_BATTANTE", 1, "..."),
    (8, 9, "PORTE", 1, "..."),
    (3, 10, "ESCALIER", 1, "..."),
    (10, 11, "PORTE_VERTE", 1, "..."),
    (10, 12, "PORTE_JAUNE", 5, "Hmm... Cette porte semble verouillée. Il vous faudrait une clef pour l'ouvrir."),
    (10, 13, "PORTE_BLEUE", 1, "..."),
    (11, 12, "PONT", 4, "Vous ne pouvez pas traverser ce pont de singe sans risquer une chute mortelle, il vous faudrait un harnais..."),
    (10, 14, "VIEIL_ESCALIER", 1, "..."),
    (14, 15, "PORTE", 2, "Cette porte semble fermée. Il vous faudrait une clef pour l'ouvrir..."),
    (9, 11, "RAPPEL", 20, "Votre aventure risque de se terminer bien rapidement, si vous tentez cela sans une bonne et solide corde."),
    (8, 16, "SORTIE", 27, "Hmm... Il vous semble que vous pourrez peut-être vous échapper par là. Pas si simple, il vous faudrait une issue...")
]

curseur.executemany(
    "INSERT INTO Jonctions (id_1, id_2, type, si, sinon) VALUES (?, ?, ?, ?, ?)",
    jonctions
)

interactions = [
    (1,     5,          3,      15,     "Reveal",       6),
    (2,     19,         18,     9,      "Reveal",       17),
    (3,     1,          7,      14,     "Reveal",       21),
    (4,     24,         13,     2,      "Reveal",       22),
    (5,     8,          17,     12,     "Reveal",       23),
    (6,     1,          9,      4,      "Reveal",       2),
    (7,     22,         23,     11,     "Reveal",       26),
    (8,     1,          1,      16,     "Win",          0),
    (9,     25,         26,     9,      "Reveal",       27),
    (10,    3,          23,     13,     "Reveal",       25)
]

curseur.executemany(
    "INSERT INTO Interactions (id, artefact_1, artefact_2, piece, effet, qui) VALUES (?, ?, ?, ?, ?, ?)",
    interactions
)

connexion.commit()
