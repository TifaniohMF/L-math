# Préparer une release sans perturber une autre branche

Cette procédure crée un worktree et une branche de release séparés. Elle ne fusionne rien dans `main` et ne modifie pas la branche de travail initiale.

Depuis le dépôt Git local, vérifiez d'abord que le répertoire de travail est propre :

```bash
git status --short --branch
```

Si des modifications sont en cours, sauvegardez-les ou committez-les avant de continuer. Créez ensuite un worktree à partir de la branche qui contient la version précédente :

```bash
git worktree add ../L-math-release-v0.9.0 -b release/v0.9.0 feat/enchachement2
```

Le nom `feat/enchachement2` correspond à la branche de base utilisée pour préparer cette livraison. Si votre dépôt a évolué depuis, choisissez explicitement la branche qui contient la version v0.8.0.

Extrayez l'archive de la v0.9.0 dans un dossier temporaire, puis copiez son contenu dans le worktree (ne copiez jamais le dossier `.git`) :

```bash
mkdir -p /tmp/l-math-v0.9.0
unzip L-math-v0.9.0.zip -d /tmp/l-math-v0.9.0
cp -a /tmp/l-math-v0.9.0/L-math-v0.9.0/. ../L-math-release-v0.9.0/
cd ../L-math-release-v0.9.0
```

Vérifiez avant de publier :

```bash
python -m unittest discover -s tests -v
python -m lmath --version
python -m lmath logistic examples/logistic_map.json --steps 8 --discard 100
python -m lmath life examples/life_blinker.json --generations 2
git diff --check
```

Créez le commit et le tag :

```bash
git add -A
git commit -m "Release v0.9.0: scientific simulations"
git tag -a v0.9.0 -m "L-math v0.9.0"
```

Publiez la branche et le tag :

```bash
git push -u origin release/v0.9.0
git push origin v0.9.0
```

Pour créer aussi la page GitHub Release et joindre l'archive, installez GitHub CLI (`gh`), authentifiez-vous avec `gh auth login`, puis exécutez :

```bash
gh release create v0.9.0 /chemin/vers/L-math-v0.9.0.zip \
  --title "L-math v0.9.0 — Scientific simulations" \
  --notes "Ajout de la suite logistique, de l'estimation de l'exposant de Lyapunov et du Jeu de la vie de Conway."
```

La publication Git et la création de la page GitHub Release sont deux opérations distinctes. Vérifiez les liens et les fichiers joints après publication.
