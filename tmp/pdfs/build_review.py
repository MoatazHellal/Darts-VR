from pathlib import Path
from html import escape
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, PageBreak
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib.enums import TA_JUSTIFY
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.lib import colors
import pypdfium2 as pdfium
from pypdf import PdfReader

OUT = Path('output/pdf')
OUT.mkdir(parents=True, exist_ok=True)
pdfmetrics.registerFont(TTFont('Arial', 'C:/Windows/Fonts/arial.ttf'))
pdfmetrics.registerFont(TTFont('ArialB', 'C:/Windows/Fonts/arialbd.ttf'))
pdfmetrics.registerFontFamily('Arial', normal='Arial', bold='ArialB', italic='Arial', boldItalic='ArialB')

sections = [
('title', 'Les menus dans les jeux vidéo : efficacité, intégration et réapprentissage'),
('meta', 'Nom : à compléter | 24 novembre 2026 | MGL 835 - Interaction humain-machine'),
('meta', 'Brouillon de travail généré avec une IA - à reprendre et à valider personnellement'),
('h', '1. Introduction'),
('p', "Dans un jeu vidéo, les menus permettent de régler des paramètres, de choisir une action ou de consulter un inventaire. Leur conception pose une question d’interaction humain-machine : comment permettre au joueur de réaliser son intention sans lui imposer un effort inutile ? Ce survol examine les menus selon trois dimensions complémentaires : la sélection d’une option, la présentation des choix et la reprise en main après une interruption. Le sujet a été retenu parce qu’il relie des décisions concrètes de conception à des enjeux de rapidité, de contrôle et de compréhension."),
('p', "Les trois articles choisis sont ceux de Kulshreshth et LaViola [1], de Smeddinck et ses collègues [2] et de Hammad et ses collègues [3]. Ils respectent tous le critère 1 de sélection : ils ont été publiés à CHI au cours des vingt dernières années, respectivement en 2014, 2016 et 2021. Leur longueur est de 10, 13 et 13 pages, ce qui dépasse le minimum de huit pages. Le troisième article porte plus largement sur le retour au jeu; les menus y constituent un problème de conception important, mais non le seul objet étudié. La question commune proposée est donc : comment concevoir des menus utilisables à différents moments de l’expérience du joueur ?"),
('h', '2. Résumé des articles'),
('s', '2.1. Sélection gestuelle des options [1]'),
('p', "Kulshreshth et LaViola cherchent à rendre les menus gestuels plus rapides et plus faciles à utiliser. Leur technique Finger-Count associe chaque option à un nombre : le joueur montre le nombre correspondant avec ses doigts. Une caméra reconnaît les gestes. Deux expériences, menées auprès de 36 participants, comparent cette technique au pointage avec maintien, à la confirmation par le pouce et aux menus gestuels radiaux. Les auteurs examinent le temps, la précision et les préférences, ainsi que la disposition des options et la profondeur des menus."),
('p', "Finger-Count est plus rapide et préféré dans les conditions étudiées. Face au menu gestuel radial, sa précision est comparable. Un mode expert permet de sélectionner sans afficher le menu. Toutefois, la séparation des doigts peut être difficile pour certaines personnes, ce qui limite l’accessibilité de la technique. Les auteurs proposent de poursuivre son évaluation dans des applications réelles et dans des environnements où les options sont placées en trois dimensions [1]."),
('s', '2.2. Présentation des choix de difficulté [2]'),
('p', "Smeddinck et ses collègues comparent trois façons d’ajuster la difficulté : un menu classique, un choix intégré au jeu et un ajustement automatique. Deux études utilisent le jeu THYFTHYF, puis une adaptation de fl0w. La première compte 40 participants et distingue des commandes gestuelles et à la manette. L’évaluation combine des questionnaires sur l’expérience du joueur et des mesures de charge de travail."),
('p', "La présentation du choix influence l’autonomie perçue. Cependant, les auteurs ne trouvent pas les améliorations attendues de l’immersion, et la plupart des autres mesures d’expérience restent proches entre les conditions. Dans fl0w, chercher les éléments permettant l’ajustement intégré peut demander un effort supplémentaire. Les auteurs soulignent ainsi l’importance des modalités d’accès au choix. Ils proposent notamment d’étudier d’autres genres de jeux, des séances plus longues et les effets distincts de la fréquence et de la facilité d’accès aux réglages [2]."),
('s', '2.3. Retrouver ses repères après une interruption [3]'),
('p', "Hammad et ses collègues explorent le retour à quatre jeux solo de longue durée par une démarche de conception autobiographique. Une chercheuse-joueuse reprend ses parties et documente ses expériences dans des journaux. Elle rencontre notamment une surcharge devant les menus et les inventaires. Les auteurs décrivent un Pivot Point, moment où elle retrouve une impression de maîtrise et se réengage dans le jeu."),
('p', "Ces observations alimentent des prototypes, dont une quête de retour dans The Witcher 3. Une première solution bloque l’inventaire, puis est remplacée par une suggestion rassurante indiquant qu’il n’est pas nécessaire de le consulter immédiatement. Les auteurs reconnaissent que retarder cet accès reste discutable. Leur travail ouvre un espace de conception plutôt qu’il ne démontre une efficacité généralisable. Ils envisagent d’étudier d’autres joueurs et de concevoir des inventaires mieux adaptés au retour après une pause [3]."),
('h', '3. Discussion comparative'),
('s', '3.1. Une même interface, trois problèmes différents'),
('p', "L’intérêt de rapprocher ces travaux est de distinguer trois étapes souvent confondues : savoir ce que l’on veut faire, trouver le moyen de le faire et exécuter la sélection. La comparaison proposée ici est une grille d’analyse du survol, et non une taxonomie validée par les articles. Elle aide à préciser ce qu’un test d’utilisabilité devrait mesurer. Une personne peut cliquer rapidement sur une option sans comprendre son effet. Une autre peut comprendre parfaitement les catégories, mais rencontrer des difficultés physiques pour valider son choix."),
('p', "Prenons l’exemple hypothétique d’un inventaire de jeu de rôle. Le joueur veut équiper un objet utile à sa prochaine mission. Une sélection rapide ne suffit pas s’il ne comprend pas la différence entre deux objets ou s’il ignore lequel correspond à son objectif. Inversement, multiplier les explications peut ralentir une personne qui connaît déjà son équipement. La conception doit donc traiter séparément l’accès à l’information, sa compréhension et l’exécution de l’action. Cela évite d’attribuer à une animation ou à un dispositif d’entrée un problème qui provient en réalité du contenu du menu."),
('s', '3.2. Efficacité et continuité du jeu'),
('p', "À partir de cette grille, il paraît utile de distinguer la vitesse d’une interaction et son coût global. Un menu peut demander peu de gestes, mais détourner longtemps l’attention du joueur. À l’inverse, une fenêtre clairement séparée du monde du jeu peut rendre une décision complexe plus confortable. Pour comparer deux interfaces, il faudrait donc mesurer le temps nécessaire pour atteindre l’objectif complet, et non seulement le temps entre l’affichage d’une option et sa sélection."),
('p', "Une autre distinction concerne le caractère volontaire de l’interruption. Ouvrir un inventaire pour réfléchir à une stratégie peut faire partie du plaisir recherché. Une interruption devient surtout problématique lorsqu’elle est imposée, répétitive ou mal adaptée à la situation. Dans un prototype, il serait pertinent de distinguer une consultation choisie d’une consultation rendue nécessaire par une information manquante. Ces deux comportements peuvent produire un même temps passé dans les menus, mais appeler des corrections différentes."),
('p', "L’intégration visuelle mérite également une évaluation séparée. Une interface cohérente avec l’univers du jeu peut être agréable sans rendre le choix plus compréhensible. Par exemple, un symbole fictif pourrait respecter l’ambiance tout en restant ambigu. Une solution envisageable serait de conserver le symbole et d’ajouter un libellé accessible à la demande. Il faudrait alors vérifier si cette aide facilite effectivement la compréhension. L’apparence, la disponibilité et la clarté sont trois qualités distinctes qu’un seul score de satisfaction risque de masquer."),
('s', '3.3. Des méthodes complémentaires, des conclusions à délimiter'),
('p', "Les méthodes des trois articles n’autorisent pas les mêmes conclusions. Une expérience contrôlée comme celle de [1] sert à isoler des différences entre techniques. Les études de [2] rapprochent les choix d’interface de l’expérience de jeu. La démarche de [3] permet de comprendre finement un vécu et d’explorer des solutions. Ces apports se complètent, mais ne se remplacent pas : une préférence mesurée en laboratoire ne prouve pas une adoption durable, et un prototype issu d’une expérience personnelle ne démontre pas un bénéfice pour tous les joueurs."),
('p', "Une limite commune au corpus retenu est l’absence d’une comparaison uniforme. Les articles ne confrontent pas les mêmes menus, les mêmes tâches et les mêmes profils. Il serait donc incorrect de les classer du meilleur au moins bon ou de calculer une performance globale à partir de leurs résultats. La synthèse permet surtout de construire des questions de conception. Elle ne permet pas d’affirmer qu’une forme précise de menu est supérieure dans tous les jeux, ni d’étendre directement les résultats à la souris, aux écrans tactiles et aux manettes."),
('s', '3.4. Concevoir pour plusieurs niveaux de familiarité'),
('p', "L’analyse conduit à envisager la familiarité comme un état variable plutôt qu’une catégorie définitive. Un même joueur peut connaître très bien les commandes, découvrir un nouveau système d’artisanat et avoir oublié le fonctionnement d’un inventaire. Étiqueter l’ensemble de son expérience comme « experte » risquerait de supprimer une aide encore utile. Une interface pourrait plutôt offrir des explications locales, indépendantes les unes des autres, sans obliger à reprendre un tutoriel complet."),
('p', "Cette souplesse doit préserver la prévisibilité. Déplacer automatiquement les commandes selon leur fréquence d’utilisation pourrait accélérer certaines tâches tout en rendant les repères instables. Une solution à tester serait de garder une organisation fixe et de permettre au joueur d’épingler ses actions fréquentes. L’aide pourrait évoluer autour d’une structure stable, au lieu de modifier cette structure. Le compromis recherché serait alors une personnalisation compréhensible, réversible et contrôlée par le joueur."),
('h', '4. Travaux futurs'),
('s', '4.1. Un prototype commun pour tester les compromis'),
('p', "Une suite pertinente serait de créer un prototype de jeu de rôle comportant un inventaire, un menu de compétences et des réglages. Les pistes qui suivent sont des propositions de ce survol, et non des résultats établis. Le prototype permettrait d’étudier une question précise : une aide contextuelle améliore-t-elle la réussite sans ralentir inutilement les joueurs familiers ? Il serait préférable de commencer par une seule modification, comme l’ajout d’explications à la demande, afin de pouvoir attribuer les différences observées à cette modification."),
('p', "Deux versions conserveraient les mêmes objets, catégories, textes et commandes. La première présenterait le menu habituel; la seconde ajouterait une aide facultative pour expliquer l’effet d’une option dans la situation courante. Les tâches pourraient être d’équiper un objet répondant à une contrainte, de retrouver une compétence ou de modifier un réglage. Le temps de réussite, les erreurs et les retours en arrière seraient enregistrés. Un entretien court permettrait ensuite de comprendre les hésitations que les traces d’interaction n’expliquent pas."),
('p', "La réussite devrait être définie avant l’expérience. Par exemple, ouvrir la bonne catégorie ne suffit pas si le joueur choisit ensuite un objet inadapté. Il faudrait distinguer les erreurs de navigation, les erreurs de compréhension et les erreurs de validation. Les analyses pourraient alors indiquer si l’aide résout le problème visé ou si elle déplace simplement la difficulté. La taille de l’échantillon devrait être déterminée à partir de l’effet recherché et d’une étude pilote, plutôt que choisie arbitrairement."),
('p', "L’ordre de présentation des versions devrait être contrebalancé. Si tous les participants découvrent d’abord le menu sans aide, leur apprentissage pourrait avantager artificiellement la seconde version. Des ensembles d’objets différents, mais de difficulté comparable, réduiraient aussi la mémorisation des réponses. Avant l’étude principale, un essai pilote vérifierait que les consignes ne révèlent pas directement l’emplacement recherché. Ces précautions rendraient la comparaison plus interprétable et éviteraient de confondre une meilleure interface avec une simple répétition de la tâche."),
('s', '4.2. Étudier le réapprentissage dans le temps'),
('p', "Une seconde étape consisterait à reprendre les tâches après une interruption planifiée. Comparer uniquement des débutants à des habitués ne permettrait pas d’isoler l’oubli. Un suivi des mêmes personnes aiderait à distinguer ce qui reste acquis et ce qui doit être rappelé. Les groupes devraient vivre des interruptions comparables, et les évaluations porter sur des tâches équivalentes. L’expérience pourrait mesurer le temps nécessaire pour retrouver son efficacité et la confiance dans ses décisions, sans présumer que ces deux dimensions évoluent ensemble."),
('p', "Une interface de retour pourrait proposer un résumé bref de la configuration actuelle, un rappel des commandes utilisées et un accès direct à une zone d’entraînement. Cette aide serait facultative et resterait accessible après sa fermeture. Il semble préférable de commencer par ce soutien explicite plutôt que par le masquage automatique de fonctions : le joueur pourrait retrouver ses repères sans devoir comprendre en plus pourquoi certains outils ont disparu. Cette préférence constitue une hypothèse de conception à tester, notamment auprès de personnes qui souhaitent explorer librement les menus."),
('p', "Il faudrait également distinguer le rappel de la commande et le rappel de la raison du choix. Un joueur peut se souvenir de la façon d’équiper une arme tout en ayant oublié pourquoi il avait construit son personnage autour de celle-ci. Un outil de reprise pourrait permettre de laisser une courte note à la fin d’une séance : objectif suivant, équipement envisagé ou décision en suspens. Son évaluation devrait inclure le coût de rédaction de cette note, car une aide au retour ne doit pas devenir une obligation pénible au moment de quitter."),
('s', '4.3. Vérifier l’accessibilité et le contrôle'),
('p', "Enfin, les travaux futurs devraient inclure des capacités motrices et visuelles variées, ainsi que plusieurs habitudes de jeu. Une amélioration moyenne pourrait cacher une difficulté importante pour une partie des participants. Il serait utile d’examiner les résultats par profils pertinents, tout en évitant des conclusions sur des sous-groupes trop petits. La sélection gestuelle pourrait être proposée comme une possibilité parmi d’autres, avec des commandes alternatives et une confirmation réglable pour les actions importantes."),
('p', "Le défi global reste de réduire l’effort inutile sans retirer les choix qui donnent de la valeur au jeu. Les outils d’évaluation devraient donc séparer la difficulté voulue, comme comparer des équipements, de la difficulté évitable, comme ne pas trouver le bouton de validation. Une démarche combinant tests contrôlés, observation de parties et suivi après interruption permettrait d’examiner ces deux dimensions. Elle offrirait une base plus solide pour concevoir des menus à la fois efficaces, compréhensibles et adaptés à l’évolution des besoins du joueur."),
]

refs = [
"[1] Kulshreshth, Arun et LaViola Jr., Joseph J. (2014). « Exploring the Usefulness of Finger-Based 3D Gesture Menu Selection ». Proceedings of the ACM Conference on Human Factors in Computing Systems (CHI), p. 1093-1102. https://doi.org/10.1145/2556288.2557122",
"[2] Smeddinck, Jan D., Mandryk, Regan L., Birk, Max V., Gerling, Kathrin M., Barsilowski, Dietrich et Malaka, Rainer (2016). « How to Present Game Difficulty Choices? Exploring the Impact on Player Experience ». Proceedings of the ACM Conference on Human Factors in Computing Systems (CHI), p. 5595-5607. https://doi.org/10.1145/2858036.2858574",
"[3] Hammad, Noor, Brierley, Owen, McKendrick, Zachary, Somanath, Sowmya, Finn, Patrick, Hammer, Jessica et Sharlin, Ehud (2021). « Homecoming: Exploring Returns to Long-Term Single Player Games ». Proceedings of the ACM Conference on Human Factors in Computing Systems (CHI), article 116, 13 pages. https://doi.org/10.1145/3411764.3445357",
]
declaration = "Ce brouillon a été généré avec ChatGPT dans Codex. L’outil a servi à rechercher et sélectionner les articles, à consulter leurs textes, à proposer la structure, à rédiger les résumés, la discussion et les pistes de travaux futurs, ainsi qu’à produire et vérifier la mise en page. Le texte n’est pas présenté comme un travail rédigé personnellement par l’étudiant. L’énoncé réserve la production du survol à l’étudiant et autorise l’IA pour améliorer son travail : ce brouillon ne constitue donc pas une version conforme à remettre telle quelle. La déclaration devra être adaptée honnêtement au travail effectivement réalisé lors de la reprise personnelle."

styles = {
 'title': ParagraphStyle('title', fontName='ArialB', fontSize=14, leading=16, spaceAfter=9, textColor=colors.HexColor('#17334D')),
 'meta': ParagraphStyle('meta', fontName='Arial', fontSize=10, leading=12, spaceAfter=5),
 'h': ParagraphStyle('h', fontName='ArialB', fontSize=10, leading=12, spaceBefore=10, spaceAfter=5, keepWithNext=True, textColor=colors.HexColor('#17334D')),
 's': ParagraphStyle('s', fontName='ArialB', fontSize=10, leading=12, spaceBefore=7, spaceAfter=4, keepWithNext=True),
 'p': ParagraphStyle('p', fontName='Arial', fontSize=10, leading=11.5, alignment=TA_JUSTIFY, spaceAfter=5),
}
def para(t, k='p'):
    t = escape(t)
    import re
    t = re.sub(r'(https://doi.org/[^\s]+)', r'<link href="\1" color="#1c557c">\1</link>', t)
    return Paragraph(t, styles[k])

story = [para(t,k) for k,t in sections]
story += [PageBreak(), para('Références', 'h')]
story += [para(t) for t in refs]
story += [Spacer(1,14),para('Déclaration d’utilisation de l’IA', 'h'),para(declaration)]
def footer(c, doc):
    c.setStrokeColor(colors.HexColor('#ccd4dc')); c.line(51,39,544,39)
    c.setFont('Arial',8); c.setFillColor(colors.HexColor('#526273'))
    c.drawString(51,26,'MGL 835 | Survol de littérature | Brouillon de travail')
    c.drawRightString(544,26,str(doc.page))

pdf=OUT/'survol_menus_jeux_video_brouillon.pdf'
doc=SimpleDocTemplate(str(pdf),pagesize=(595.28,841.89),leftMargin=51,rightMargin=51,topMargin=45,bottomMargin=52,title=sections[0][1],author='Brouillon généré avec ChatGPT')
doc.build(story,onFirstPage=footer,onLaterPages=footer)

html=['<!doctype html><html lang="fr"><meta charset="utf-8"><title>Survol - Menus dans les jeux vidéo</title><style>body{font:10pt Arial;line-height:1.15;max-width:17.4cm;margin:2cm auto;color:#111}h1{font-size:14pt;color:#17334d}h2,h3{font-size:10pt}p{text-align:justify}header p{text-align:left}a{color:#1c557c}.refs{break-before:page}@media print{body{margin:0}@page{size:A4;margin:1.6cm 1.8cm}}</style><body>']
for k,t in sections:
    tag={'title':'h1','meta':'p','h':'h2','s':'h3','p':'p'}[k]
    html.append(f'<{tag}>{escape(t)}</{tag}>')
html.append('<section class="refs"><h2>Références</h2>')
for t in refs:
    import re
    html.append('<p>'+re.sub(r'(https://doi.org/[^\s]+)',r'<a href="\1">\1</a>',escape(t))+'</p>')
html.append('<h2>Déclaration d’utilisation de l’IA</h2><p>'+escape(declaration)+'</p></section></body></html>')
(OUT/'survol_menus_jeux_video_modifiable.html').write_text('\n'.join(html),encoding='utf-8')
r=PdfReader(str(pdf))
print('Total pages:',len(r.pages))
for i,p in enumerate(r.pages):
    txt=p.extract_text(); print(i+1,'words:',len(txt.split()),'end:',txt[-150:].replace('\n',' '))
render=pdfium.PdfDocument(str(pdf))
from PIL import Image,ImageOps,ImageDraw
thumbs=[]
for i in range(len(render)):
    im=render[i].render(scale=1.3).to_pil().convert('RGB')
    im.save(f'tmp/pdfs/review-page-{i+1}.png')
    im.thumbnail((420,595)); thumbs.append(im)
contact=Image.new('RGB',(420*len(thumbs),595),'#d4d7da')
for i,im in enumerate(thumbs): contact.paste(im,(i*420,0))
contact.save('tmp/pdfs/review-contact.png')
