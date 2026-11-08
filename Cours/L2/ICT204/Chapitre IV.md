# CHAPITRE : LES RESSOURCES 

Une ressource est une entité materille et logicielle dont a basoin les processuces pour s'executer 

comme ressource , on peut citer :
 - les processeur 
 - la RAM
Les ressources logicielles 
- les varriables 

pour exploiter la ressource , le processuce passe par trois grandes phases : 
- le processuce solicite la ressource 
- utilise la ressouce 
- liberère la ressource 

une ressource est dite critique , lorsque des acces concurants a cette ressource peuvent mener a un etat incoherent 


### NOTION DE CONCURENCE 

on parle de situation de concurance ou de competition pour decrire un situation donc l'issue depant de lodre dans lequel les operations sont effectué.
Une section critique est une section du programme manipulant la ressource critique

Pour qu'une situation de concurance ne mene pas a une situation de il faut :
- interdire les processuces de lire ou d'ecrire ou lire  les ressources partagés au mm moment 
- les