# Architecture

## Principes

- bibliothèque indépendante de l'interface CLI ;
- dépendances externes nulles dans la version initiale ;
- validation explicite des dimensions ;
- exceptions spécifiques ;
- fonctions déterministes autant que possible ;
- tests exécutables avec `unittest`.

## Couches

1. `mathlab/linalg.py` : algorithmes et opérations mathématiques.
2. `mathlab/errors.py` : erreurs du domaine.
3. `mathlab/cli.py` : interface terminal.
4. `tests/` : tests de non-régression.
5. `benchmarks/` : mesures indicatives.
6. `docs/` : théorie, architecture et feuille de route.

## Évolution Python / C / C++

Le code Python sert de référence lisible. Une future implémentation C devra respecter le même contrat fonctionnel et passer les mêmes cas de test. Le C++ pourra ensuite fournir des structures de matrices, des itérateurs et des algorithmes plus avancés.

Aucune réécriture native ne sera acceptée sans benchmark comparatif, tests de correction et vérification de la portabilité.
