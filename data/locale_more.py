# Copyright 2026 emkay-voice
#
# Licensed under the Apache License, Version 2.0 (the "License");
# you may not use this file except in compliance with the License.
# You may obtain a copy of the License at
#
#     http://www.apache.org/licenses/LICENSE-2.0
#
# Unless required by applicable law or agreed to in writing, software
# distributed under the License is distributed on an "AS IS" BASIS,
# WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND, either express or implied.
# See the License for the specific language governing permissions and
# limitations under the License.

"""Intents, dialogs and skill.json in Emkay's further languages - Italian,
Dutch, Portuguese (Brazil and Portugal), Catalan, Galician and Basque.
Read by build_locale_files.py. Machine-assisted; corrections welcome
(OVOS Translate). "what is a {term}" is not here: tools/make_vocab.py
writes it as vocabulary (WhatIs.voc), see WHAT_IS."""

INTENTS = {
    "it-it": {
        "formula_of": ["qual è la formula per {property} di un {shape}", "qual è la formula per {property} del {shape}"],
        "pythagoras_theorem": ["cos'è il teorema di pitagora", "qual è il teorema di pitagora"],
        "area_of_rectangle": ["qual è l'area di un rettangolo con lunghezza {length} e larghezza {width}"],
        "perimeter_of_rectangle": ["qual è il perimetro di un rettangolo con lunghezza {length} e larghezza {width}"],
        "area_of_square": ["qual è l'area di un quadrato con lato {side}"],
        "perimeter_of_square": ["qual è il perimetro di un quadrato con lato {side}"],
        "area_of_triangle": ["qual è l'area di un triangolo con base {base} e altezza {height}"],
        "area_of_circle": ["qual è l'area di un cerchio con raggio {radius}"],
        "circumference_of_circle": ["qual è la circonferenza di un cerchio con raggio {radius}"],
        "hypotenuse_of_right_triangle": ["qual è l'ipotenusa di un triangolo rettangolo con cateti {leg_a} e {leg_b}"],
    },
    "nl-nl": {
        "formula_of": ["wat is de formule voor de {property} van een {shape}"],
        "pythagoras_theorem": ["wat is de stelling van pythagoras"],
        "area_of_rectangle": ["wat is de oppervlakte van een rechthoek met lengte {length} en breedte {width}"],
        "perimeter_of_rectangle": ["wat is de omtrek van een rechthoek met lengte {length} en breedte {width}"],
        "area_of_square": ["wat is de oppervlakte van een vierkant met zijde {side}"],
        "perimeter_of_square": ["wat is de omtrek van een vierkant met zijde {side}"],
        "area_of_triangle": ["wat is de oppervlakte van een driehoek met basis {base} en hoogte {height}"],
        "area_of_circle": ["wat is de oppervlakte van een cirkel met straal {radius}"],
        "circumference_of_circle": ["wat is de omtrek van een cirkel met straal {radius}"],
        "hypotenuse_of_right_triangle": ["wat is de schuine zijde van een rechthoekige driehoek met rechthoekszijden {leg_a} en {leg_b}"],
    },
    "pt-br": {
        "formula_of": ["qual é a fórmula para {property} de um {shape}", "qual é a fórmula da {property} do {shape}"],
        "pythagoras_theorem": ["o que é o teorema de pitágoras", "qual é o teorema de pitágoras"],
        "area_of_rectangle": ["qual é a área de um retângulo com comprimento {length} e largura {width}"],
        "perimeter_of_rectangle": ["qual é o perímetro de um retângulo com comprimento {length} e largura {width}"],
        "area_of_square": ["qual é a área de um quadrado com lado {side}"],
        "perimeter_of_square": ["qual é o perímetro de um quadrado com lado {side}"],
        "area_of_triangle": ["qual é a área de um triângulo com base {base} e altura {height}"],
        "area_of_circle": ["qual é a área de um círculo com raio {radius}"],
        "circumference_of_circle": ["qual é a circunferência de um círculo com raio {radius}"],
        "hypotenuse_of_right_triangle": ["qual é a hipotenusa de um triângulo retângulo com catetos {leg_a} e {leg_b}"],
    },
    "ca-es": {
        "formula_of": ["quina és la fórmula de {property} d'un {shape}"],
        "pythagoras_theorem": ["què és el teorema de pitàgores", "quin és el teorema de pitàgores"],
        "area_of_rectangle": ["quina és l'àrea d'un rectangle de llargada {length} i amplada {width}"],
        "perimeter_of_rectangle": ["quin és el perímetre d'un rectangle de llargada {length} i amplada {width}"],
        "area_of_square": ["quina és l'àrea d'un quadrat de costat {side}"],
        "perimeter_of_square": ["quin és el perímetre d'un quadrat de costat {side}"],
        "area_of_triangle": ["quina és l'àrea d'un triangle de base {base} i altura {height}"],
        "area_of_circle": ["quina és l'àrea d'un cercle de radi {radius}"],
        "circumference_of_circle": ["quina és la circumferència d'un cercle de radi {radius}"],
        "hypotenuse_of_right_triangle": ["quina és la hipotenusa d'un triangle rectangle amb catets {leg_a} i {leg_b}"],
    },
    "gl-es": {
        "formula_of": ["cal é a fórmula de {property} dun {shape}"],
        "pythagoras_theorem": ["que é o teorema de pitágoras", "cal é o teorema de pitágoras"],
        "area_of_rectangle": ["cal é a área dun rectángulo de longo {length} e ancho {width}"],
        "perimeter_of_rectangle": ["cal é o perímetro dun rectángulo de longo {length} e ancho {width}"],
        "area_of_square": ["cal é a área dun cadrado de lado {side}"],
        "perimeter_of_square": ["cal é o perímetro dun cadrado de lado {side}"],
        "area_of_triangle": ["cal é a área dun triángulo de base {base} e altura {height}"],
        "area_of_circle": ["cal é a área dun círculo de raio {radius}"],
        "circumference_of_circle": ["cal é a circunferencia dun círculo de raio {radius}"],
        "hypotenuse_of_right_triangle": ["cal é a hipotenusa dun triángulo rectángulo con catetos {leg_a} e {leg_b}"],
    },
    "eu-es": {
        "formula_of": ["zein da {shape} baten {property} kalkulatzeko formula"],
        "pythagoras_theorem": ["zer da pitagorasen teorema", "zein da pitagorasen teorema"],
        "area_of_rectangle": ["zein da {length} luzera eta {width} zabalera dituen laukizuzen baten azalera"],
        "perimeter_of_rectangle": ["zein da {length} luzera eta {width} zabalera dituen laukizuzen baten perimetroa"],
        "area_of_square": ["zein da {side} aldeko karratu baten azalera"],
        "perimeter_of_square": ["zein da {side} aldeko karratu baten perimetroa"],
        "area_of_triangle": ["zein da {base} oinarri eta {height} altuera dituen triangelu baten azalera"],
        "area_of_circle": ["zein da {radius} erradioko zirkulu baten azalera"],
        "circumference_of_circle": ["zein da {radius} erradioko zirkulu baten zirkunferentzia"],
        "hypotenuse_of_right_triangle": ["zein da {leg_a} eta {leg_b} katetoak dituen triangelu zuzen baten hipotenusa"],
    },
}
INTENTS["pt-pt"] = dict(INTENTS["pt-br"])

DIALOGS = {
    "it-it": {
        "definition": "{term}: {definition}",
        "term_not_understood": "non conosco un termine chiamato {term}",
        "formula_of": "{property} di un {shape} è {formula}",
        "formula_not_understood": "non ho una formula per {property} di un {shape}",
        "pythagoras_theorem": "il teorema di pitagora dice che {formula}",
        "number_not_understood": "non ho capito quel numero",
        "area_of_rectangle": "l'area di un rettangolo con lunghezza {length} e larghezza {width} è {area}",
        "perimeter_of_rectangle": "il perimetro di un rettangolo con lunghezza {length} e larghezza {width} è {perimeter}",
        "area_of_square": "l'area di un quadrato con lato {side} è {area}",
        "perimeter_of_square": "il perimetro di un quadrato con lato {side} è {perimeter}",
        "area_of_triangle": "l'area di un triangolo con base {base} e altezza {height} è {area}",
        "area_of_circle": "l'area di un cerchio con raggio {radius} è {area}",
        "circumference_of_circle": "la circonferenza di un cerchio con raggio {radius} è {circumference}",
        "hypotenuse_of_right_triangle": "l'ipotenusa di un triangolo rettangolo con cateti {leg_a} e {leg_b} è {hypotenuse}",
    },
    "nl-nl": {
        "definition": "{term}: {definition}",
        "term_not_understood": "ik ken geen begrip dat {term} heet",
        "formula_of": "de {property} van een {shape} is {formula}",
        "formula_not_understood": "ik heb geen formule voor de {property} van een {shape}",
        "pythagoras_theorem": "de stelling van pythagoras zegt dat {formula}",
        "number_not_understood": "dat getal heb ik niet verstaan",
        "area_of_rectangle": "de oppervlakte van een rechthoek met lengte {length} en breedte {width} is {area}",
        "perimeter_of_rectangle": "de omtrek van een rechthoek met lengte {length} en breedte {width} is {perimeter}",
        "area_of_square": "de oppervlakte van een vierkant met zijde {side} is {area}",
        "perimeter_of_square": "de omtrek van een vierkant met zijde {side} is {perimeter}",
        "area_of_triangle": "de oppervlakte van een driehoek met basis {base} en hoogte {height} is {area}",
        "area_of_circle": "de oppervlakte van een cirkel met straal {radius} is {area}",
        "circumference_of_circle": "de omtrek van een cirkel met straal {radius} is {circumference}",
        "hypotenuse_of_right_triangle": "de schuine zijde van een rechthoekige driehoek met rechthoekszijden {leg_a} en {leg_b} is {hypotenuse}",
    },
    "pt-br": {
        "definition": "{term}: {definition}",
        "term_not_understood": "não conheço nenhum termo chamado {term}",
        "formula_of": "{property} de um {shape} é {formula}",
        "formula_not_understood": "não tenho uma fórmula para {property} de um {shape}",
        "pythagoras_theorem": "o teorema de pitágoras diz que {formula}",
        "number_not_understood": "não entendi esse número",
        "area_of_rectangle": "a área de um retângulo com comprimento {length} e largura {width} é {area}",
        "perimeter_of_rectangle": "o perímetro de um retângulo com comprimento {length} e largura {width} é {perimeter}",
        "area_of_square": "a área de um quadrado com lado {side} é {area}",
        "perimeter_of_square": "o perímetro de um quadrado com lado {side} é {perimeter}",
        "area_of_triangle": "a área de um triângulo com base {base} e altura {height} é {area}",
        "area_of_circle": "a área de um círculo com raio {radius} é {area}",
        "circumference_of_circle": "a circunferência de um círculo com raio {radius} é {circumference}",
        "hypotenuse_of_right_triangle": "a hipotenusa de um triângulo retângulo com catetos {leg_a} e {leg_b} é {hypotenuse}",
    },
    "ca-es": {
        "definition": "{term}: {definition}",
        "term_not_understood": "no conec cap terme que es digui {term}",
        "formula_of": "{property} d'un {shape} és {formula}",
        "formula_not_understood": "no tinc cap fórmula per a {property} d'un {shape}",
        "pythagoras_theorem": "el teorema de pitàgores diu que {formula}",
        "number_not_understood": "no he entès aquest número",
        "area_of_rectangle": "l'àrea d'un rectangle de llargada {length} i amplada {width} és {area}",
        "perimeter_of_rectangle": "el perímetre d'un rectangle de llargada {length} i amplada {width} és {perimeter}",
        "area_of_square": "l'àrea d'un quadrat de costat {side} és {area}",
        "perimeter_of_square": "el perímetre d'un quadrat de costat {side} és {perimeter}",
        "area_of_triangle": "l'àrea d'un triangle de base {base} i altura {height} és {area}",
        "area_of_circle": "l'àrea d'un cercle de radi {radius} és {area}",
        "circumference_of_circle": "la circumferència d'un cercle de radi {radius} és {circumference}",
        "hypotenuse_of_right_triangle": "la hipotenusa d'un triangle rectangle amb catets {leg_a} i {leg_b} és {hypotenuse}",
    },
    "gl-es": {
        "definition": "{term}: {definition}",
        "term_not_understood": "non coñezo ningún termo chamado {term}",
        "formula_of": "{property} dun {shape} é {formula}",
        "formula_not_understood": "non teño unha fórmula para {property} dun {shape}",
        "pythagoras_theorem": "o teorema de pitágoras di que {formula}",
        "number_not_understood": "non entendín ese número",
        "area_of_rectangle": "a área dun rectángulo de longo {length} e ancho {width} é {area}",
        "perimeter_of_rectangle": "o perímetro dun rectángulo de longo {length} e ancho {width} é {perimeter}",
        "area_of_square": "a área dun cadrado de lado {side} é {area}",
        "perimeter_of_square": "o perímetro dun cadrado de lado {side} é {perimeter}",
        "area_of_triangle": "a área dun triángulo de base {base} e altura {height} é {area}",
        "area_of_circle": "a área dun círculo de raio {radius} é {area}",
        "circumference_of_circle": "a circunferencia dun círculo de raio {radius} é {circumference}",
        "hypotenuse_of_right_triangle": "a hipotenusa dun triángulo rectángulo con catetos {leg_a} e {leg_b} é {hypotenuse}",
    },
    "eu-es": {
        "definition": "{term}: {definition}",
        "term_not_understood": "ez dut ezagutzen izen hau duen terminorik: {term}",
        "formula_of": "{shape}, {property}: {formula}",
        "formula_not_understood": "ez daukat formularik honetarako: {shape}, {property}",
        "pythagoras_theorem": "pitagorasen teoremak dio {formula}",
        "number_not_understood": "ez dut zenbaki hori ulertu",
        "area_of_rectangle": "{length} luzera eta {width} zabalera dituen laukizuzen baten azalera {area} da",
        "perimeter_of_rectangle": "{length} luzera eta {width} zabalera dituen laukizuzen baten perimetroa {perimeter} da",
        "area_of_square": "{side} aldeko karratu baten azalera {area} da",
        "perimeter_of_square": "{side} aldeko karratu baten perimetroa {perimeter} da",
        "area_of_triangle": "{base} oinarri eta {height} altuera dituen triangelu baten azalera {area} da",
        "area_of_circle": "{radius} erradioko zirkulu baten azalera {area} da",
        "circumference_of_circle": "{radius} erradioko zirkulu baten zirkunferentzia {circumference} da",
        "hypotenuse_of_right_triangle": "{leg_a} eta {leg_b} katetoak dituen triangelu zuzen baten hipotenusa {hypotenuse} da",
    },
}
DIALOGS["pt-pt"] = dict(DIALOGS["pt-br"], number_not_understood="não percebi esse número")

SKILL_JSON = {
    "it-it": {
        "name": "Geometria",
        "description": "Conoscenze di geometria - definizioni di figure e termini, formule e calcoli per rettangoli, quadrati, triangoli, cerchi e il teorema di Pitagora. Completamente offline.",
        "examples": ["cos'è un rombo", "qual è l'area di un rettangolo con lunghezza 5 e larghezza 3",
                     "qual è l'ipotenusa di un triangolo rettangolo con cateti 3 e 4", "cos'è il teorema di pitagora"],
        "tags": ["geometria", "matematica", "figure"],
    },
    "nl-nl": {
        "name": "Meetkunde",
        "description": "Kennis van meetkunde - definities van figuren en begrippen, formules en berekeningen voor rechthoeken, vierkanten, driehoeken, cirkels en de stelling van Pythagoras. Volledig offline.",
        "examples": ["wat is een ruit", "wat is de oppervlakte van een rechthoek met lengte 5 en breedte 3",
                     "wat is de schuine zijde van een rechthoekige driehoek met rechthoekszijden 3 en 4",
                     "wat is de stelling van pythagoras"],
        "tags": ["meetkunde", "wiskunde", "figuren"],
    },
    "pt-br": {
        "name": "Geometria",
        "description": "Conhecimentos de geometria - definições de figuras e termos, fórmulas e cálculos para retângulos, quadrados, triângulos, círculos e o teorema de Pitágoras. Totalmente offline.",
        "examples": ["o que é um losango", "qual é a área de um retângulo com comprimento 5 e largura 3",
                     "qual é a hipotenusa de um triângulo retângulo com catetos 3 e 4", "o que é o teorema de pitágoras"],
        "tags": ["geometria", "matemática", "figuras"],
    },
    "ca-es": {
        "name": "Geometria",
        "description": "Coneixements de geometria - definicions de figures i termes, fórmules i càlculs per a rectangles, quadrats, triangles, cercles i el teorema de Pitàgores. Totalment fora de línia.",
        "examples": ["què és un rombe", "quina és l'àrea d'un rectangle de llargada 5 i amplada 3",
                     "quina és la hipotenusa d'un triangle rectangle amb catets 3 i 4", "què és el teorema de pitàgores"],
        "tags": ["geometria", "matemàtiques", "figures"],
    },
    "gl-es": {
        "name": "Xeometría",
        "description": "Coñecementos de xeometría - definicións de figuras e termos, fórmulas e cálculos para rectángulos, cadrados, triángulos, círculos e o teorema de Pitágoras. Totalmente sen conexión.",
        "examples": ["que é un rombo", "cal é a área dun rectángulo de longo 5 e ancho 3",
                     "cal é a hipotenusa dun triángulo rectángulo con catetos 3 e 4", "que é o teorema de pitágoras"],
        "tags": ["xeometría", "matemáticas", "figuras"],
    },
    "eu-es": {
        "name": "Geometria",
        "description": "Geometriako ezagutza - irudien eta terminoen definizioak, formulak eta kalkuluak laukizuzen, karratu, triangelu, zirkulu eta Pitagorasen teoremarako. Konexiorik gabe.",
        "examples": ["zer da erronboa", "zein da 5 luzera eta 3 zabalera dituen laukizuzen baten azalera",
                     "zer da pitagorasen teorema"],
        "tags": ["geometria", "matematika", "irudiak"],
    },
}
SKILL_JSON["pt-pt"] = dict(SKILL_JSON["pt-br"], description="Conhecimentos de geometria - definições de figuras e termos, fórmulas e cálculos para retângulos, quadrados, triângulos, círculos e o teorema de Pitágoras. Totalmente offline.")

# "what is ..." for tools/make_vocab.py (WhatIs.voc)
WHAT_IS = {
    "it-it": ["cos'è", "cosa è", "che cos'è"],
    "nl-nl": ["wat is", "wat is een"],
    "pt-br": ["o que é", "o que é um", "o que é uma"],
    "pt-pt": ["o que é", "o que é um", "o que é uma"],
    "ca-es": ["què és", "què és un", "què és una"],
    "gl-es": ["que é", "que é un", "que é unha"],
    "eu-es": ["zer da"],
}
