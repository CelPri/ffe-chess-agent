# Données extraites de Wikichess sur les ouvertures principales
OPENINGS_DATA = [
    {
        "name": "Défense Sicilienne",
        "text": """
        La Défense Sicilienne commence par les coups 1.e4 c5. C'est l'ouverture la plus populaire
        au niveau mondial contre 1.e4. Les noirs cherchent un jeu asymétrique et déséquilibré,
        offrant d'excellentes chances de contre-jeu. La Sicilienne est caractérisée par une lutte
        pour le centre où les noirs évitent la symétrie en jouant c5 plutôt que e5.

        La variante Najdorf (1.e4 c5 2.Nf3 d6 3.d4 cxd4 4.Nxd4 Nf6 5.Nc3 a5) est la plus jouée
        au plus haut niveau. Elle a été popularisée par le champion du monde Miguel Najdorf et
        est utilisée par des joueurs comme Bobby Fischer, Garry Kasparov et Magnus Carlsen.

        La variante Dragon (1.e4 c5 2.Nf3 d6 3.d4 cxd4 4.Nxd4 Nf6 5.Nc3 g6) est une des plus
        agressives. Les noirs fianchettent leur fou en g7 créant une diagonale puissante.
        L'attaque Yougoslave avec 9.0-0-0 est la réponse la plus tranchante des blancs.

        La variante Scheveningen (1.e4 c5 2.Nf3 d6 3.d4 cxd4 4.Nxd4 Nf6 5.Nc3 e6) offre
        une structure solide aux noirs avec les pions en e6 et d6. Kasparov l'a beaucoup utilisée.
        """
    },
    {
        "name": "Partie Italienne",
        "text": """
        La Partie Italienne commence par 1.e4 e5 2.Nf3 Nc6 3.Bc4. C'est une des plus anciennes
        ouvertures connues, datant du 16ème siècle. Les blancs visent le centre et le point f7,
        case faible dans le camp noir.

        Le Giuoco Piano (3...Bc5) est la réponse classique. Après 4.c3 Nf6 5.d4, les blancs
        cherchent à établir un centre de pions fort. La variante moderne avec 5.d3 est plus
        positionelle et évite les complications.

        L'Attaque des Deux Cavaliers (3...Nf6) mène à des jeux très tactiques. Après 4.Ng5,
        les blancs attaquent f7 immédiatement. La meilleure réponse des noirs est 4...d5
        avec le sacrifice de pion 5.exd5 Na5.

        La Variante hongroise (3...Be7) est plus solide mais passive. Les noirs visent
        une défense solide sans chercher le contre-jeu immédiat.
        """
    },
    {
        "name": "Défense Française",
        "text": """
        La Défense Française commence par 1.e4 e6. Les noirs préparent la riposte d5 au
        prochain coup. C'est une ouverture solide et stratégique qui mène souvent à des
        structures de pions caractéristiques.

        La variante d'Avance (3.e5) pousse le pion blanc en avant créant une chaîne de pions.
        Les noirs attaquent la base de cette chaîne avec c5 et jouent Nc6, Qb6 pour exercer
        une pression sur d4.

        La variante Winawer (3.Nc3 Bb4) est la plus combative. Après 4.e5 c5 5.a3 Bxc3+
        6.bxc3, les blancs ont la paire de fous mais une structure de pions endommagée.
        Cette variante mène à des positions très complexes et déséquilibrées.

        La variante Tarrasch (3.Nd2) est plus positionelle. Les blancs évitent le doublement
        de pions mais le cavalier en d2 bloque temporairement le fou c1.

        La variante d'échange (3.exd5 exd5) mène à des positions symétriques où les blancs
        essaient d'exploiter leur légère initiative.
        """
    },
    {
        "name": "Gambit Dame",
        "text": """
        Le Gambit Dame commence par 1.d4 d5 2.c4. Les blancs offrent un pion pour obtenir
        le contrôle du centre. Ce n'est pas un vrai gambit car si les noirs prennent avec
        2...dxc4, les blancs récupèrent facilement le pion.

        Le Gambit Dame Accepté (2...dxc4) donne aux noirs un pion en c4 difficile à tenir.
        Après 3.Nf3 Nf6 4.e3, les blancs récupèrent le pion et obtiennent un centre solide.

        Le Gambit Dame Refusé (2...e6) est la réponse la plus solide. Les noirs maintiennent
        le centre mais enferment le fou c8. La libération par c5 ou e5 est l'objectif principal.

        La Défense slave (2...c6) renforce d5 et garde ouvertes les options pour le fou c8.
        C'est une des défenses les plus populaires au plus haut niveau.

        La Défense semi-slave combine e6 et c6, offrant solidité et flexibilité. Le Gambit
        Meran et la variante Botvinnik sont particulièrement complexes.
        """
    },
    {
        "name": "Ouverture Espagnole",
        "text": """
        L'Ouverture Espagnole (Ruy Lopez) commence par 1.e4 e5 2.Nf3 Nc6 3.Bb5. C'est une
        des ouvertures les plus étudiées de l'histoire des échecs. Les blancs exercent une
        pression indirecte sur e5 en attaquant le défenseur du pion.

        La variante Morphy (3...a6 4.Ba4 Nf6) est la plus jouée. Les noirs chassent le fou
        et développent leur cavalier. Après 5.0-0 Be7 6.Re1, on arrive dans la principale
        ligne de l'Espagnole fermée.

        La Défense Marshall (8...d5) est un gambit agressif inventé par Frank Marshall.
        Les noirs sacrifient un pion pour obtenir une attaque puissante contre le roi blanc.
        Cette variante a été très analysée et reste populaire aujourd'hui.

        La variante ouverte (5...Nxe4) mène à des complications tactiques immédiates.
        Les noirs sacrifient la qualité de leur position pour un jeu actif.

        La variante berlinoise (3...Nf6) est devenue très populaire à l'ère moderne.
        Elle mène souvent à des finales légèrement favorables aux blancs mais très solides
        pour les noirs. Kramnik l'a utilisée pour battre Kasparov en 2000.
        """
    },
    {
        "name": "Défense Nimzo-Indienne",
        "text": """
        La Défense Nimzo-Indienne commence par 1.d4 Nf6 2.c4 e6 3.Nc3 Bb4. Les noirs
        épinglent le cavalier blanc et exercent une pression sur e4. C'est une des défenses
        les plus solides et populaires contre 1.d4.

        La variante classique (4.Qc2) évite le doublement de pions. Les blancs maintiennent
        la paire de fous et visent e4. C'est la ligne la plus jouée au plus haut niveau.

        La variante Rubinstein (4.e3) est solide et positionelle. Les blancs consolident
        leur centre avant de développer leurs pièces.

        La variante Sämisch (4.a3) force l'échange immédiat sur c3. Après 4...Bxc3+ 5.bxc3,
        les blancs ont la paire de fous mais des pions doublés en c3 et c4.

        La variante Leningrad (4.Bg5) crée des complications tactiques avec la menace de
        prendre en f6 et créer des faiblesses dans le camp noir.
        """
    },
    {
        "name": "Ouverture Catalane",
        "text": """
        L'Ouverture Catalane commence par 1.d4 Nf6 2.c4 e6 3.g3. Les blancs préparent le
        fianchetto du fou en g2, créant une pression durable sur la diagonale a8-h1.

        La variante ouverte (4...dxc4) donne aux noirs un pion extra temporaire. Après
        5.Bg2, les blancs exercent une pression sur c4 et le centre noir.

        La variante fermée (4...Be7) maintient la tension au centre. Les noirs se développent
        solidement avant de décider comment traiter la pression sur d5.

        La Catalane est une ouverture très positionelle favorisée par des joueurs comme
        Vladimir Kramnik et Magnus Carlsen. Elle offre une légère pression durable sans
        risques excessifs.
        """
    },
    {
        "name": "Défense est-indienne",
        "text": """
        La Défense est-indienne commence par 1.d4 Nf6 2.c4 g6 3.Nc3 Bg7. Les noirs
        fianchettent leur fou et cèdent temporairement le centre pour le contre-attaquer.

        La variante classique (4.e4 d6 5.Nf3 0-0 6.Be2) est la plus positionelle. Les
        blancs maintiennent un grand centre de pions que les noirs vont attaquer avec e5 ou c5.

        La variante Sämisch (5.f3) est très agressive. Les blancs construisent un centre
        massif et préparent une attaque sur le flanc roi.

        La variante des quatre pions (5.f4) est encore plus ambitieuse avec 4 pions au centre.
        Les noirs doivent réagir énergiquement avec c5 ou e5.

        La variante Mar del Plata est la plus tactique. Après e5, les blancs jouent sur
        le flanc dame et les noirs attaquent sur le flanc roi dans une course parallèle.
        """
    }
]