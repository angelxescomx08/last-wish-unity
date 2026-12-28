#!/usr/bin/env python3
"""Relic icons of the ones that only an event gives (Domain/EventRelics) and of the three each hero is born with (LegendContent.Traits), at 32x32 in the words of legend_kit.py.
Run it after legend_relic_icons.py (and Tools/GildRelics.py last).
Usage: python Tools/VfxLab/event_relic_icons.py [--check] [--preview DIR]        needs Python 3.10+, numpy and Pillow.
"""
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)

import synergy_relic_icons as atlas  # noqa: E402
import legend_kit as kit  # noqa: E402

A = {
    # ---- the ones she is born with
    'Petaca Abollada': 'P steel 6,9 26,9 28,14 27,29 5,29 4,14; p grey 17,13 25,12 24,20 19,18; l iron 18,14 23,19 .5; l white 7,13 7,24 .7; R brass 12,3 20,9; r gold 13,4 19,5; h red 12.5,20 .8; l brass 20,6 27,10 .5',
    'Rueda de Cerillas': 'E wood 16,16 6; e choc 16,16 3.4; L paper 16,9 16,4 1; L paper 23,16 28,16 1; L paper 16,23 16,28 1; L paper 9,16 4,16 1; L paper 21,11 25,7 1; L paper 21,21 25,25 1; L paper 11,21 7,25 1; L paper 11,11 7,7 1; E fire 16,3 2; E blue 28,16 2; E green 16,29 2; E white 4,16 2; E fire 26,6 1.8; E blue 26,26 1.8; E green 6,26 1.8; E white 6,6 1.8; e gold 16,16 1.4',
    'Monedero Ajeno': 'P purple 5,15 11,9 21,9 27,15 28,26 22,30 10,30 4,26; R gold 9,7 23,11; E gold 13,6 2; E gold 19,6 2; E gold 25,27 3.4; e yellow 25,27 1.6; P paper 6,17 13,16 14,22 7,23; l red 7,20 12,19 .5; l pink 20,14 23,20 .5',
    # ---- the first floors
    'Cucharón de la Rata': 'L steel 27,2 14,20 1.6; E steel 10,23 8,6; e lime 10,22 6,3.6; e yellow 8,21 1; e orange 12,22.6 1; O steel 28,2 2 .7; l grey 3,14 4,9 .6; l grey 8,13 9,8 .6; l grey 13,13 14,8 .6',
    'Medalla de Madera': 'P red 8,0 15,0 18,12 13,13; P blue 24,0 17,0 14,12 19,13; E wood 16,20 10; e dark 16,20 7.4; e wood 16,20 6.6; l dark 16,16 16,24 .8; l dark 14,17.4 16,16 .8; l dark 13.4,24 18.6,24 .8; e white 11,15 1.2',
    'Sello del Caracol': 'R paper 3,3 29,29; r white 5,5 27,27; E orange 18,14 7.4; O choc 18,14 4.4 .7; e choc 18,14 1.4; P lime 7,24 25,24 27,21 11,19 9,12 6,12 6,20; e ink 7,11 .9; l lime 7,13 5,8 .6; l lime 9,13 10,8 .6; l red 21,25 27,25 .6',
    'Toga del Champiñón': 'P green 10,12 22,12 28,30 4,30; p tox 14,13 18,13 20,30 12,30; E red 16,8 13,6.4; r red 4,8 28,11; e white 11,6 1.8; e white 19,4.6 1.6; e white 23,8.6 1.3; l green 9,18 7,29 .6; l green 23,18 25,29 .6',
    'Lágrima de Sal': 'P ice 16,1 25,17 24,25 16,30 8,25 7,17; p white 13,12 11,20 14,24 16,18; l blue 20,14 22,22 .6; S white 26,6 3.4 4; S white 6,8 2.4 4; e cyan 19,26 1.4',
    'Partitura Muda': 'P paper 5,3 25,1 28,28 7,30; l choc 8,9 24,7 .4; l choc 8,12 24,10 .4; l choc 9,15 25,13 .4; l choc 9,20 25,18 .4; l choc 9,23 25,21 .4; l choc 10,26 26,24 .4; l red 12,8 22,22 1; l red 21,8 13,23 1',
    'Velo de la Difunta': 'P white 5,9 16,2 27,9 28,24 24,30 20,26 16,31 12,26 8,30 4,24; l grey 10,9 8,26 .5; l grey 16,6 16,28 .5; l grey 22,9 24,26 .5; E red 9,6 2.4; E pink 16,3 2.6; E red 23,6 2.4; e ink 13,16 1.1; e ink 19,16 1.1',
    'Sello del Auditor': 'E wood 16,5 5,4; R wood 14,8 18,17; P choc 8,17 24,17 26,22 6,22; r red 6,22 26,25; l red 4,29 28,29 .8; l red 7,31 25,31 .5; e white 14,4 1.3',
    'Minuto Repetido': 'E gold 11,14 9; e paper 11,14 6.6; l ink 11,14 11,9.4 .7; l ink 11,14 14,15 .7; E gold 21,19 9; e paper 21,19 6.6; l ink 21,19 21,14.4 .7; l ink 21,19 24,20 .7; R gold 9,1 13,5; R gold 19,6 23,10',
    'Aplauso Congelado': 'P ice 4,6 13,1 28,5 30,20 22,31 7,28 1,17; P skin 9,24 8,14 11,7 14,8 14,19 17,24 13,28; P skin 24,23 25,13 22,7 19,8 19,18 16,23 20,27; l white 5,9 10,5 .7; l white 26,8 28,16 .6; l blue 4,20 8,26 .5',
    'Corazón de la Dragona': 'H red 16,18 1.25; p blue 16,8 24,5 29,12 26,20 16,30; l white 8,9 11,8 .8; E fire 9,17 2.4; T cyan 22,17 2.6; P iron 13,4 16,1 19,4 18,9 14,9; l iron 4,24 9,29 .8; l iron 28,24 23,29 .8',
    # ---- the stories that go on
    'Remo del Barquero': 'L wood 28,3 13,18 1.7; P wood 14,14 18,18 9,30 3,31 2,28; l gold 21,7 24,10 1; l paper 8,24 5,28 .5; T cyan 22,24 2; T cyan 27,18 1.5; l cyan 16,30 30,30 .7',
    'Último Brote': 'P wood 8,20 24,20 22,30 10,30; R wood 6,18 26,22; L green 16,18 16,8 1; P green 16,10 7,9 4,2 13,3; P lime 16,8 24,6 28,0 19,0; e white 8,4 1; S yellow 27,13 2.6 4; S yellow 5,14 2 4',
    'Contrato Quemado': 'P paper 5,2 27,2 26,18 21,22 17,17 12,24 6,19; p dark 26,18 21,22 17,17 12,24 6,19 6,15 12,19 17,13 21,18 26,14; l choc 9,6 22,6 .5; l choc 9,9 20,9 .5; E fire 21,24 2.6,3.4; E fire 12,27 2.2,3; E fire 17,21 2,3; l red 9,12 14,12 .7',
    'Máscara sin Rostro': 'P white 5,6 16,3 27,6 26,20 16,31 6,20; p grey 16,3 27,6 26,20 16,31; l purple 16,4 16,30 .5; e purple 11,14 3,1.4; e purple 21,14 3,1.4; l gold 5,6 1,3 .8; l gold 27,6 31,3 .8; e gold 16,8 1.6',
    'Ventana de la Torre': 'P stone 5,31 5,13 9,5 16,1 23,5 27,13 27,31; p navy 8,28 8,14 11,8 16,5 21,8 24,14 24,28; e paper 18,13 3.6; e navy 19.4,12 3; e white 12,20 .8; e white 20,22 .8; e white 11,12 .7; L wood 16,5 16,28 .7; L wood 8,18 24,18 .7; R stone 3,28 29,31',
    'Llave del Corazón': 'H red 16,9 .95; h pink 13,7 .4; h ink 16,9 .36; L red 16,15 16,30 1.5; L red 17,24 22,24 1.3; L red 17,29 24,29 1.3; l wine 11,16 8,21 .7; l wine 21,16 24,20 .7',
    'Polluelo de Latón': 'E brass 15,19 9.5; E brass 21,10 6; e ink 23,9 1.3; e white 22.6,8.5 .5; P orange 26,10 31,11.6 26,13; P gold 6,17 14,16 12,24 5,23; l choc 12,28 11,31 .8; l choc 18,28 19,31 .8; e gold 15,25 1; e gold 19,22 1; O iron 3,12 2.4 .7; l iron 5,14 8,17 .7',
    'Campana sin Voz': 'P steel 12,7 20,7 23,18 27,24 5,24 9,18; E steel 16,4 2.4; L red 7,14 25,20 1.4; L red 8,19 24,13 1.4; E iron 16,27 2.6; l white 12,10 11,16 .7',
    'Nombre Devuelto': 'P gold 3,9 24,9 30,16 24,23 3,23; e ink 25,16 1.6; l choc 7,13 11,19 .8; l choc 11,13 11,19 .8; l choc 7,13 7,19 .8; l choc 14,13 14,19 .8; l choc 14,13 18,13 .8; l choc 14,16 17,16 .8; l choc 14,19 18,19 .8; O steel 28,10 3 .7; l white 5,11 20,11 .5',
    'Aguja del Norte': 'E navy 16,16 14; O gold 16,16 13 .9; P red 16,2 20,16 12,16; P white 16,30 20,16 12,16; e gold 16,16 2; e gold 27,16 .9; e gold 5,16 .9; l white 14,8 15,5 .5',
    'Sombra Pequeña': 'P black 11,9 21,9 24,20 27,30 5,30 8,20; E black 16,8 7; e white 13,8 1.4; e white 19,8 1.4; l black 9,18 3,13 1.2; l black 23,18 29,13 1.2; l purple 8,29 24,29 .6; p purple 14,24 18,24 20,30 12,30',
    'Corona de la Noche': 'P navy 3,25 2,8 9,15 16,3 23,15 30,8 29,25; r blue 3,24 29,28; e yellow 16,12 3.4; e navy 17.6,11 2.8; S white 8,20 2 4; S white 24,20 2 4; e white 2,7 1.3; e white 30,7 1.3; e white 16,2 1.3; S yellow 16,21 1.8 4',
    # ---- from the fourth floor on
    'Párpado de Cristal': 'P ice 2,16 9,8 23,8 30,16 23,24 9,24; e white 16,16 8,6; e cyan 16,17 4.6; e ink 16,17 2; p glass 2,16 9,8 23,8 30,16 22,13 10,13; l white 8,10 14,9 .7; l cyan 6,24 4,28 .7; l cyan 16,26 16,30 .7; l cyan 26,24 28,28 .7',
    'Violín de Hueso': 'P bone 11,14 15,11 19,14 18,18 21,22 20,28 15,31 10,28 9,22 12,18; L choc 15,1 15,14 1.3; e bone 15,2 2; l ink 15,3 15,27 .4; r choc 12,25 18,26; e ink 12.4,21 .8; e ink 17.8,21 .8; L wood 30,6 19,30 .7; l white 31,8 20,31 .3',
    'Maleta del Exilio': 'P choc 3,10 29,10 29,28 3,28; R wood 11,5 21,10; r dark 13,7 19,10; r gold 7,10 9,28; r gold 23,10 25,28; P paper 11,15 20,14 21,20 12,21; l red 13,17 18,17 .5; e gold 16,25 1.4; l white 4,12 6,12 .6',
    'Corazón de Reloj': 'H brass 16,17 1.3; e paper 16,15 7; l ink 16,15 16,10 .8; l ink 16,15 20,17 .8; e red 16,15 1.3; R gold 14,1 18,6; e ink 16,9.6 .6; e ink 21.4,15 .6; e ink 10.6,15 .6; e ink 16,20.4 .6; O gold 27,26 3 1; O gold 5,25 2.4 .9',
    'Diente de la Montaña': 'P bone 6,4 26,4 27,14 20,31 14,20 9,28 5,14; p stone 6,4 26,4 25,8 7,8; l white 9,10 10,18 .8; l stone 20,10 19,22 .6; e green 9,3 1.8; e green 22,3 1.6; e white 16,3 1.6',
    'Médula de Estrella': 'P bone 9,8 13,5 27,19 28,24 23,25 9,11; E bone 7,8 3.4; E bone 11,4 3.4; E bone 25,28 3.4; E bone 29,24 3.4; p cyan 11,9 12,8 25,21 24,22; S yellow 24,8 5; S white 8,24 3 4; e white 23,7 1',
    'Mazo del Subastador': 'P wood 7,4 21,4 21,14 7,14; R gold 9,4 11,14; R gold 17,4 19,14; L wood 16,14 25,26 1.7; P navy 3,24 18,24 20,30 1,30; e paper 26,7 4; e navy 27.6,6 3.4; l white 9,2 16,2 .5',
    'El Deseo que Quedaba': 'P gold 3,20 12,17 22,18 31,13 28,21 20,27 9,27; R gold 11,27 19,30; E gold 15,16 3; O gold 4,18 3 .8; P fire 27,13 24,7 27,0 30,6 30,11; e yellow 27.4,9 1.6; S white 14,6 4 4; S white 6,9 2.4 4; l white 11,20 16,19 .7',
    # ---- 2026-12-28, the two hundred new events
    'Paraguas Remendado': 'P red 1,16 5,7 16,2 27,7 31,16 26,14 21,16 16,14 11,16 6,14; P gold 5,7 11,4 11,16 6,14; P teal 21,4 27,7 26,14 21,16; l white 8,7 9,12 .5; l dark 16,2 16,14 .5; L wood 16,14 16,28 1.2; L wood 16,28 20,30 1.2; L wood 20,30 22,27 1.2',
    'Tarro de Miel Negra': 'P dark 7,10 25,10 27,27 23,31 9,31 5,27; p ink 8,14 24,14 25,27 22,30 10,30 7,27; l white 9,13 8,24 .8; R paper 6,5 26,10; l red 6,8 26,8 .7; P gold 10,19 22,19 22,26 10,26; e ink 16,22 1.6; l ink 13,24 19,24 .5; P dark 12,10 15,10 14,17 13,17',
    'Peón Ascendido': 'E bone 16,13 5.4; P bone 13,17 19,17 22,26 10,26; R bone 7,26 25,31; r white 9,27 23,28; P gold 9,9 10,1 14,5 16,0 18,5 22,1 23,9; e red 16,6 1.2; e white 13.6,11.4 1.4; l stone 19,18 21,25 .8; S yellow 27,14 2.4 4; S yellow 5,16 2 4',
    'Perro de Hojalata': 'P steel 5,14 22,14 24,24 5,24; P steel 20,5 30,8 30,15 21,17; P iron 20,5 23,1 25,7; e ink 26,9.6 1.2; R red 19,16 24,18; R steel 6,24 9,31; R steel 19,24 22,31; L iron 5,15 1,8 1; l white 7,16 18,16 .7; r teal 9,18 18,22; l white 10,20 17,20 .5; e ink 30,10 1',
    'Boleto Capicúa': 'P paper 2,9 30,6 31,23 3,26; r red 5,11 27,13; l dark 7,17 11,17 .8; l dark 11,17 8,23 .8; l dark 14,17 14,23 .8; l dark 18,17 18,22 .8; l dark 21,16 25,16 .8; l dark 25,16 22,22 .8; e dark 2.6,17 1.6; e dark 30.6,14 1.6; S yellow 26,4 3 4',
    'Vela de San Nadie': 'P paper 11,15 21,15 22,29 10,29; l white 13,17 13,27 .8; E paper 12,16 2; O gold 16,8 8 1; E fire 16,8 3.4,5; e yellow 16,9 1.8,3; R brass 6,28 26,31; e gold 5,28 1.6; l orange 6,16 3,19 .6; l orange 26,16 29,19 .6',
    'Cuerda del Apuntador': 'P red 1,2 12,2 9,16 4,31 1,31; P red 31,2 20,2 23,16 28,31 31,31; l wine 5,4 4,28 .6; l wine 27,4 28,28 .6; R gold 0,0 31,4; L wood 16,4 16,20 1.3; E gold 16,23 3; P gold 13,25 19,25 21,31 11,31; l white 15,6 15,18 .4',
    'Pulgar del Herrero': 'P choc 9,18 23,16 25,30 9,31; R gold 8,26 26,29; P skin 11,20 10,10 13,3 18,2 21,7 21,19; p pink 13,5 17,4 18,8 13,9; l choc 12,14 19,13 .5; S fire 27,8 3.4 4; S yellow 5,8 2.6 4; e orange 28,18 1; e orange 4,18 .9',
    'Caracola Infinita': 'P pink 2,18 8,6 20,3 29,11 28,22 18,29 8,27; O red 17,15 10 1; O orange 18,15 6.6 1; O red 18.6,15 3.6 .9; e wine 19,15 1.4; P paper 2,18 9,20 8,27 3,25; l white 9,8 15,5 .8; l white 5,14 7,11 .6',
    'Botón del Ascensor': 'R brass 3,1 29,31; r iron 5,3 27,29; E gold 16,15 9; E red 16,15 6.6; e pink 13.6,12.6 1.8; l white 10,26 14,26 .7; l white 18,26 22,26 .7; e yellow 7,5 .8; e yellow 25,5 .8; e yellow 7,27 .8; e yellow 25,27 .8',
    'Hueso del Futuro': 'P bone 8,20 20,8 24,12 12,24; E bone 7,21 3.6; E bone 11,25 3.6; E bone 21,7 3.6; E bone 25,11 3.6; l stone 14,18 17,16 .8; l white 9,19 19,9 .7; O cyan 16,16 14 .7; e cyan 16,2 1.2; e cyan 30,16 1.2; e cyan 16,30 1.2; e cyan 2,16 1.2',
    'Retrato que Envejece': 'R gold 3,1 29,31; r wine 6,4 26,28; E skin 16,14 5,6; P grey 10,12 12,6 20,6 22,12 19,9 13,9; P grey 12,18 20,18 18,24 14,24; e ink 14,14 .8; e ink 18,14 .8; P navy 8,28 10,23 22,23 24,28; e gold 4,2 1.4; e gold 28,2 1.4; e gold 4,30 1.4; e gold 28,30 1.4',
    'Moneda de Cero': 'E gold 16,16 14; O brass 16,16 12 .8; e ink 16,16 6,8; e brass 16,16 3.4,5.4; l white 7,9 11,5 1; l yellow 25,21 22,25 .8; S white 27,5 3 4',
    'Tu Otra Mitad': 'P skin 15,3 8,5 5,13 8,22 15,26; p navy 17,3 24,5 27,13 24,22 17,26; P choc 15,2 7,4 5,11 10,8 15,8; p blue 17,2 25,4 27,11 22,8 17,8; e ink 10.6,14 1.1; e white 21.4,14 1.3; l white 16,1 16,29 .7; l red 10,20 14,20 .6; l cyan 18,20 22,20 .6; S yellow 16,30 2 4',
    'Piedra del Fondo': 'P stone 4,22 8,12 17,8 26,13 29,23 22,29 9,29; p grey 9,14 17,10 22,13 14,17; l dark 18,18 24,25 .7; l white 9,15 13,12 .7; O gold 16,5 4 .8; l gold 16,9 16,14 .7; e gold 16,18 1.6; l gold 6,31 27,31 .8',
    'Leche de la Noche': 'P glass 9,8 23,8 24,28 20,31 12,31 8,28; p navy 9,14 23,14 24,27 20,30 12,30 8,27; R paper 10,3 22,8; e white 12,18 .8; e white 19,21 1; e white 14,26 .8; S yellow 20,16 1.8 4; l white 10,11 10,24 .7; e purple 16,24 2; l red 11,5 21,5 .6',
    'Perla de los Escalones': 'P stone 1,31 1,26 9,26 9,21 17,21 17,16 25,16 25,11 31,11 31,31; l white 1,26 9,26 .6; l white 9,21 17,21 .6; l white 17,16 25,16 .6; E paper 11,11 7; e white 9,9 2.4; e pink 14,14 1.8; S white 22,5 2.6 4',
    'Marco Vacío': 'R gold 2,2 30,30; r ink 7,7 25,25; r navy 8,8 24,24; e gold 3,3 2; e gold 29,3 2; e gold 3,29 2; e gold 29,29 2; l white 9,20 20,9 .7; l blue 13,22 22,13 .5; L wood 16,3 11,0 .6; L wood 16,3 21,0 .6; e yellow 16,28 1',
    'Pluma que Cae hacia Arriba': 'P white 8,27 7,16 14,6 24,1 24,12 17,22 11,26; p cyan 13,20 18,12 23,3 23,11 17,21; l blue 6,31 22,4 .7; l blue 12,18 8,17 .4; l blue 16,12 11,12 .4; l blue 15,17 20,16 .4; P gold 27,24 24,28 30,28; P gold 27,17 24,21 30,21; l white 9,16 14,8 .5',
    'Estrella sin Nacer': 'E navy 16,17 13,14; O purple 16,17 13 .7; S yellow 16,17 8 5; e white 16,17 2.6; e blue 8,9 .8; e blue 24,24 .9; e blue 23,8 .7; e blue 9,25 .7; l white 6,10 10,6 .8; l purple 16,3 14,0 .6; l purple 16,3 19,1 .6',
}
ICONS = {name: (lambda c, text=text: kit.draw(c, text)) for name, text in A.items()}

if __name__ == '__main__':
    sys.exit(atlas.main(ICONS, __doc__, 'event_relic_icons.py', 'event_relics.png'))
