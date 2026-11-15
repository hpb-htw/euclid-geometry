# Euclid Geometry

Dieses Paket implementiert eine 2D-Geometrie-Engine, die die Konstruktion
klassischer euklidischer Figuren erleichtern soll.
Die Konstruktionen lassen sich mit [PyCairo](https://pycairo.readthedocs.io/en/latest/)
(statische Bilder) oder [Manim](https://www.manim.community/)
(Animationen und statische Bilder) rendern.
Parallel dazu entsteht das Paket `manim-euclid`, das eine Brücke zur Manim-API schlägt.

Euclid Geometry ist stark vom exzellenten LaTeX-Paket
[tkz-elements](https://ctan.org/pkg/tkz-elements) inspiriert und im Wesentlichen
eine Portierung davon nach Python. Dank der ausführlichen Dokumentation von
tkz-elements lässt sich die Portierung zuverlässig umsetzen.

Die Beispiele in den folgenden Abschnitten stammen aus der Dokumentation von
tkz-elements und sind hier in Python umgesetzt.


## Herkunft und Lizenz

Der Quellcode von Euclid Geometry steht unter der MIT-Lizenz (siehe `LICENCE`).

Teile dieses Projekts sind von [tkz-elements](https://ctan.org/pkg/tkz-elements)
abgeleitet (Konzept, großen Teil von API-Design, Beispiele aus der Dokumentation). 
tkz-elements steht unter der LaTeX Project Public License 1.3c. Für diese Teile gelten die
Bedingungen der LPPL weiterhin; Details in `THIRD_PARTY.md`.

tkz-elements steht unter der
[LaTeX Project Public License (LPPL), Version 1.3c](https://www.latex-project.org/lppl/lppl-1-3c/).