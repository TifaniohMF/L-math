# Interpolation et approximation numérique

## 1. Interpolation de Lagrange

Pour des abscisses distinctes \(x_0,\ldots,x_n\), il existe un unique polynôme de degré au plus \(n\) passant par les points \((x_i,y_i)\). La forme de Lagrange est

\[
P_n(x)=\sum_{i=0}^{n} y_i L_i(x),\qquad
L_i(x)=\prod_{j\ne i}\frac{x-x_j}{x_i-x_j}.
\]

L'implémentation `lagrange_evaluate` évalue directement cette expression. Elle ne développe pas le polynôme en coefficients monomiaux.

## 2. Différences divisées de Newton

On définit récursivement

\[
f[x_i]=y_i,\qquad
f[x_i,\ldots,x_{i+k}]=\frac{f[x_{i+1},\ldots,x_{i+k}]-f[x_i,\ldots,x_{i+k-1}]}{x_{i+k}-x_i}.
\]

Le polynôme s'écrit

\[
P_n(x)=f[x_0]+f[x_0,x_1](x-x_0)+\cdots+f[x_0,\ldots,x_n]\prod_{j=0}^{n-1}(x-x_j).
\]

`newton_coefficients` renvoie les coefficients de différences divisées, et `newton_evaluate` utilise une évaluation emboîtée. Ajouter un nouveau point ne demande pas de recalculer les anciens coefficients dans une implémentation incrémentale.

## 3. Moindres carrés polynomiaux

Pour ajuster un polynôme de degré \(d\), on construit la matrice de conception

\[
V_{ij}=x_i^j,\quad 0\le i<m,\quad 0\le j\le d.
\]

On cherche \(c\) minimisant \(\|Vc-y\|_2\). MathLab utilise une factorisation QR par Gram-Schmidt modifié avec une seconde passe d'orthogonalisation, puis résout \(Rc=Q^Ty\). Cette approche évite de former les équations normales \(V^TVc=V^Ty\), qui élèvent le conditionnement au carré.

Les coefficients renvoyés sont en puissances croissantes : \(p(x)=c_0+c_1x+\cdots+c_dx^d\). La fonction renvoie aussi la norme euclidienne des résidus.

## 4. Complexité indicative

- Lagrange direct : \(O(n^2)\) opérations par évaluation.
- Différences divisées : \(O(n^2)\) pour construire les coefficients ; \(O(n)\) par évaluation.
- Moindres carrés QR dense : \(O(md^2)\) opérations pour \(m\) points et degré \(d\), avec \(O(md)\) mémoire.

Ces ordres sont indicatifs. Les méthodes polynomiales peuvent devenir mal conditionnées pour des degrés élevés ou des abscisses mal réparties. Pour des problèmes exigeants, il faudra considérer les bases orthogonales, le centrage/échelonnement des données et des méthodes QR plus robustes.
