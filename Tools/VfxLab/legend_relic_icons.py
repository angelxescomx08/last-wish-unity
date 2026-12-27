#!/usr/bin/env python3
"""Relic icons for the third lot of relics (Domain LegendRelics: families that transform her, relics that bring relics, burning and melting without end), drawn by code at 32x32 like the original
relic icons (one object, ink outline, light from the upper left, transparent background) and added to the game's relic atlas: Assets/Resources/Game/Relics/relics.png + relics.json (by relic name).

Each one is a line of parts in the words of legend_kit.py. Run it after breaker_relic_icons.py (and Tools/GildRelics.py last).
Usage:
  python Tools/VfxLab/legend_relic_icons.py                 # add (or redraw) the icons in the atlas
  python Tools/VfxLab/legend_relic_icons.py --check         # exit 1 if the atlas does not hold the current icons
  python Tools/VfxLab/legend_relic_icons.py --preview DIR   # also a x6 sheet of the icons
Needs Python 3.10+, numpy and Pillow.
"""
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)

import synergy_relic_icons as atlas  # noqa: E402
import legend_kit as kit  # noqa: E402

A = {
    # ---- the ones with a rule of their own
    'Peonza Eterna': 'L iron 16,2 16,7 1.4; P red 5,11 27,11 24,17 17,29 15,29 8,17; p gold 6,12 26,12 25,15 7,15; e gold 16,11 10,2.6; e red 16,10.6 6,1.4; l gold 10,18 15,26 .5; A cyan 16,16 14.5 200,250 .6; A cyan 16,16 14.5 290,340 .6',
    'Cafetera de Cien Tazas': 'O iron 25,16 5 1.3; P iron 8,8 23,8 25,28 6,28; p steel 9,9 13,9 11,27 8,27; R brass 7,17 24,20; P iron 10,4 21,4 23,8 8,8; E red 15.5,3 2; r fire 10,29 21,30; l white 4,6 2,3 .6; l white 5,2 4,0 .6; e fire 15.5,23.5 2.4',
    'Tocar Fondo': 'P stone 2,20 10,14 22,14 30,20 27,29 5,29; p black 8,17 24,17 21,25 11,25; e black 16,17 8,2.4; L red 16,2 16,11 1.3; P red 11,10 21,10 16,17; l stone 5,23 8,26 .5; l stone 24,23 26,26 .5',
    'Vista Perfecta': 'O steel 9,15 6 1.6; O steel 23,15 6 1.6; L steel 14,14 18,14 1.1; e cyan 9,15 4.4; e cyan 23,15 4.4; l white 7,13 9,11 .7; l white 21,13 23,11 .7; L steel 3,12 1,8 1; L steel 29,12 31,8 1; S gold 26,25 4.4 4',
    'Leche de Soja': 'P white 7,12 25,12 25,29 7,29; P white 7,12 12,4 20,4 25,12; R green 11,2 21,4; r green 8,19 24,25; e lime 12,22 2.4,1.8; e lime 19,22 2.4,1.8; l white 9,14 9,17 .6',
    'Un Solo Ojo': 'E white 16,16 13,9; e blue 16,16 6; e ink 16,16 3; e white 13.6,13.4 1.6; L choc 4,8 16,4 28,8 1.4; l red 5,17 9,16 .4; l red 27,18 24,17 .4',
    'El Dinero es Poder': 'P wine 6,14 14,8 21,8 27,14 28,26 22,30 10,30 5,26; L gold 12,9 22,9 1.3; P wine 11,3 21,3 20,8 13,8; X gold 16.5,20 5.4 1.3; E gold 27,28 3; E gold 6,28 3; e yellow 26,27 1; e yellow 5,27 1',
    'Balanza Equilibrada': 'L gold 16,4 16,27 1.2; L gold 4,8 28,8 1.1; R gold 10,27 22,29; E gold 16,4 2.2; l gold 4,8 1,17 .4; l gold 4,8 8,17 .4; l gold 28,8 25,17 .4; l gold 28,8 31,17 .4; P red 0,17 9,17 7,21 2,21; P blue 23,17 32,17 30,21 25,21',
    'Pareja de Langostas': 'E red 10,20 4,7; L red 7,14 3,9 1.1; L red 13,14 15,8 1.1; E red 3,7 2.4,3; E red 15,6 2.4,3; E orange 22,20 4,7; L orange 19,14 18,9 1.1; L orange 25,14 29,9 1.1; E orange 29,7 2.4,3; l red 7,27 5,30 .8; l red 13,27 13,30 .8; l orange 25,27 27,30 .8; l orange 19,27 19,30 .8; H pink 16,27 .55',
    'Gema del Alma': 'P purple 9,6 23,6 29,14 16,30 3,14; p pink 9,6 13,14 3,14; p pink 16,30 12,14 20,14; l white 5,13 9,8 .6; T cyan 16,15 3.4; t white 16,15.6 1.6; l purple 23,6 20,14 .4; L gold 16,0 16,5 .7; l gold 12,3 20,3 .6',
    'Ojo del Mandato': 'P wine 2,16 9,8 23,8 30,16 23,24 9,24; e white 16,16 9.5,6.5; e red 16,16 5.4; p ink 16,11 18,16 16,21 14,16; l ink 11,16 21,16 .5; l wine 16,3 16,6 .9; l wine 7,5 9,7 .9; l wine 25,5 23,7 .9',
    'Escudo del Tiempo': 'P bronze 5,4 27,4 27,17 16,30 5,17; e paper 16,14 8; l ink 16,14 16,8 .7; l ink 16,14 20,16 .7; e gold 16,14 1.4; l ink 16,7 16,7 .5; l ink 23,14 23,14 .5; l ink 9,14 9,14 .5; l ink 16,21 16,21 .5'.replace('bronze', 'brass'),
    'Red de Voleibol': 'L wood 4,5 4,30 1.2; L wood 28,5 28,30 1.2; r white 4,7 28,9; l grey 5,12 27,12 .4; l grey 5,16 27,16 .4; l grey 10,9 10,19 .4; l grey 16,9 16,19 .4; l grey 22,9 22,19 .4; r white 4,19 28,20; E yellow 20,6 5.4; l blue 15,5 25,7 .6; l blue 19,1 20,11 .5',
    'Sofá del Café': 'P orange 5,8 27,8 28,20 4,20; R orange 1,14 6,26; R orange 26,14 31,26; R orange 6,19 26,25; l red 16,9 16,24 .5; l choc 5,28 5,30 1; l choc 27,28 27,30 1; r yellow 8,20 24,20; E white 16,3 3,2; r white 14,3 18,6; l grey 15,0 16,-1 .4',
    'Pluma de Cuervo': 'P black 26,2 29,6 24,17 13,25 8,24 10,16 18,6; l grey 27,4 6,29 .6; l black 18,9 21,13 .4; l black 14,14 17,18 .4; p navy 24,5 27,6 23,14 19,15; T red 5,29 1.4',
    'Bola de Boliche': 'E navy 16,17 12.5; e blue 11,11 3.6,3; e white 10,10 1.4; e ink 18,12 1.9; e ink 22.6,15 1.9; e ink 17.6,17 1.9; r stone 6,30 26,31',
    'Pez de Tres Ojos': 'P teal 23,16 31,8 29,16 31,25; E teal 15,18 11,9.5; p navy 6,23 24,23 20,27 10,27; P teal 13,10 17,4 21,11; E white 9,13 2.4; E white 15,12 2.4; E white 12,18 2.4; e ink 9,13.6 1; e ink 15,12.6 1; e ink 12,18.6 1; l bone 5,22 8,24 11,22 14,24 .6; L iron 11,8 7,3 3,4 .6; E yellow 2.6,5.6 1.9',
    # ---- decks, burning, melting
    'Incinerador': 'P iron 6,6 26,6 28,30 4,30; R iron 9,1 14,6; r black 8,13 24,25; p fire 10,25 10,19 13,21 15,14 18,19 21,16 22,25; p yellow 13,25 14,21 16,18 18,22 19,25; r steel 8,9 24,10; l grey 10,0 7,-1 .8; r iron 11,13 11,25; r iron 16,13 16,25; r iron 21,13 21,25',
    'Compostera': 'P wood 5,14 27,14 25,30 7,30; l dark 11,15 12,29 .5; l dark 16,15 16,29 .5; l dark 21,15 20,29 .5; E choc 16,13 11,3.4; L green 16,12 16,4 .9; P green 16,6 9,2 8,7 14,9; P green 16,5 24,0 25,6 18,8; e lime 11,5 1.6',
    'Estante Vacío': 'R wood 3,3 29,29; r black 6,6 26,13; r black 6,17 26,26; R red 6,19 9,26; r wood 12,22 12,26; l grey 21,7 26,6 .4; l grey 21,7 26,10 .4; l grey 23,6 24,11 .3; r gold 7,21 8,21',
    'Anillo de la Alquimista': 'O gold 16,20 8.5 2.2; P pink 11,8 16,2 21,8 16,13; p white 13,7 16,4 16,8; l gold 10,11 13,13 1; l gold 22,11 19,13 1; e cyan 5,8 1; e cyan 27,6 1.3; e cyan 25,12 .8',
    'Fotocopiadora': 'R grey 3,13 29,28; R steel 5,8 27,13; r cyan 7,10 25,11; r black 6,17 20,19; r green 23,17 25,18; r red 23,20 25,21; P white 8,19 19,19 20,27 7,27; l blue 10,22 17,22 .4; l blue 10,24 15,24 .4; P white 12,1 23,1 22,8 11,8; l blue 14,3 20,3 .4; l blue 14,5 18,5 .4',
    'Moneda con Hilo': 'L white 25,0 23,6 18,8 16,12 .5; E gold 14,21 9; e yellow 14,21 6.4; X gold 14,21 3.6 1; e white 10,16 1.4; E white 16,11 1.4',
    'Palanca Atascada': 'R iron 4,18 20,30; r red 6,20 18,22; L steel 12,18 22,6 1.4; E red 24,4 4; e white 22.6,2.6 1.2; L yellow 8,14 17,13 1.2; L yellow 9,17 16,10 1; r gold 7,25 17,27; l grey 26,14 29,12 .5; l grey 27,18 30,18 .5',
    'Garantía de Devolución': 'P paper 5,3 24,3 27,6 27,29 5,29; l choc 9,8 21,8 .5; l choc 9,12 22,12 .5; l choc 9,16 17,16 .5; A green 17,22 6 60,330 1.1; P green 17,13 23,16 17,19; E gold 9,24 3.4; e yellow 9,24 1.6',
    'Espada Colgante': 'L bone 16,0 16,5 .5; E gold 16,6 2; L wood 16,8 16,11 1.4; R gold 9,11 23,13; P steel 13,14 19,14 19,25 16,31 13,25; l white 15,15 15,25 .5; l bone 16,1 17,2 .4; l grey 5,20 7,24 .5; l grey 27,20 25,24 .5',
    'Visión Doble': 'E white 10,12 9,6.5; e green 10,12 4; e ink 10,12 2; E white 22,21 9,6.5; e purple 22,21 4; e ink 22,21 2; e white 8.6,10.6 1; e white 20.6,19.6 1',
    'Una Caja Dentro de Otra': 'P wood 2,12 30,12 28,30 4,30; r dark 3,12 29,14; P red 8,9 24,9 23,22 9,22; r gold 15,9 17,22; P blue 12,5 20,5 19,14 13,14; r yellow 15,5 16,14; l yellow 16,5 12,2 .7; l yellow 16,5 20,2 .7',
    'Suscripción Mensual': 'P wood 3,12 16,8 29,12 29,26 16,31 3,26; p orange 3,12 16,16 16,31 3,26; l paper 16,16 16,30 .5; p paper 10,10 14,9 27,13 23,14; R white 18,1 28,9; r red 18,1 28,3; l choc 20,5 26,5 .4; l choc 20,7 24,7 .4; e gold 23,21 2.4',
    'Corona Averiada': 'P gold 4,24 3,9 10,15 16,5 20,13 29,8 28,24; R gold 4,24 28,28; e red 10,26 1.6; e blue 16,26 1.6; e green 22,26 1.6; p ink 19,12 21,17 19,20 22,24 23,24 21,20 23,17 21,12; E pink 16,4 1.6; l red 24,3 27,1 .6; l red 27,5 30,4 .6',
    'Tecla de Reinicio': 'P grey 3,10 29,10 31,29 1,29; P white 6,6 26,6 28,23 4,23; A red 16,14.5 5.6 40,320 1.3; P red 19,6 25,9 19,13',
    'Último Certificado': 'P paper 3,5 29,5 29,24 3,24; l gold 4,6 28,6 .5; l gold 4,23 28,23 .5; l choc 8,10 24,10 .6; l choc 7,14 19,14 .4; l choc 7,17 16,17 .4; P red 21,22 19,31 23,29 26,31 26,22; E red 23,20 4.6; S gold 23,20 3',
    'Caos': 'E purple 16,16 7; e pink 14,14 3; e white 13,13 1.2; L purple 16,9 16,1 1.2; L purple 16,23 16,31 1.2; L purple 9,16 1,16 1.2; L purple 23,16 31,16 1.2; L purple 11,11 5,5 1.2; L purple 21,11 27,5 1.2; L purple 11,21 5,27 1.2; L purple 21,21 27,27 1.2; p red 13,1 19,1 16,-2; e red 16,1 1.6; e cyan 16,31 1.6; e yellow 1,16 1.6; e green 31,16 1.6',
    'Boleto Dorado': 'P gold 2,11 27,5 30,18 5,25; p yellow 5,13 25,8 27,16 7,21; S gold 16,14.6 4.6; l choc 8,16 9,20 .4; l choc 23,10 25,14 .4; S white 27,26 3.4 4; S white 5,5 2.6 4',
    'Baraja de los Cien Poemas': 'P red 9,5 28,8 25,30 6,27; P paper 5,3 23,3 23,26 5,26; l choc 19,6 19,18 .6; l choc 15,6 15,21 .6; l choc 11,6 11,14 .6; l red 8,20 11,23 .5; e pink 9,21 2; e pink 11,19 1.4',
    'Arca Rebosante': 'P wood 3,15 29,15 28,30 4,30; r gold 3,19 29,20; R gold 14,17 18,23; P wood 3,15 5,6 27,6 29,15; p black 5,14 27,14 25,9 7,9; P blue 7,4 13,2 15,12 9,13; P red 14,1 20,1 20,12 14,12; P green 21,3 27,5 24,14 19,12; r white 16,4 18,8',
    'Cinturón Negro': 'P black 2,11 30,11 30,17 2,17; P black 12,10 20,10 20,18 12,18; P black 12,18 16,18 10,30 5,28; P black 16,18 20,18 27,28 22,30; r gold 3,13 5,15; r gold 6,13 6,15; l grey 14,12 18,12 .5; p gold 7,26 11,28 10,30 6,28',
    'Bonsái': 'P blue 6,23 26,23 23,29 9,29; r navy 8,30 11,31; r navy 21,30 24,31; L choc 16,23 15,18 19,14 17,9 1.6; E green 10,13 6,3.6; E green 23,11 6,3.6; E green 16,6 7,4; e lime 13,4 2,1; e lime 8,12 2,1; e lime 21,10 2,1',
    # ---- cats
    'Cola del Gato': 'L black 6,29 14,28 20,22 21,14 26,8 25,3 2.6; l grey 7,28 14,26 19,21 .6; e white 25,3 2.4; e white 24.4,4.4 1.6',
    'Pata del Gato': 'P black 11,16 21,16 22,31 10,31; E black 16,14 9,8; e pink 16,17 4.4,3.4; e pink 9.6,12 1.9; e pink 13.4,8.6 1.9; e pink 18.6,8.6 1.9; e pink 22.4,12 1.9; r red 10,26 22,28; e gold 16,28 1.8',
    'Collar con Cascabel': 'O red 16,12 10 1.7; e gold 8,9 .8; e gold 24,9 .8; e gold 16,2.4 .8; E gold 16,24 5.6; r ink 11,24 21,24; e ink 16,27 1.4; l ink 16,27 16,29 .4; e white 14,21 1.2',
    'Ojo de Gato': 'E tox 16,16 13,10; p ink 16,7 19,16 16,25 13,16; e white 11,12 2; e lime 21,20 2,1.4; L black 2,14 9,6 16,4 23,6 30,14 1.2',
    'Bola de Pelo': 'E grey 16,18 11,10; l black 8,14 14,20 20,16 .5; l black 10,23 18,24 24,19 .5; l white 9,17 14,12 21,13 .5; l black 5,16 2,14 .5; l black 27,18 30,16 .5; l black 14,8 13,4 .5; l black 20,9 23,5 .5; l black 23,27 26,30 .5',
    'Gato de Nueve Vidas': 'P black 6,14 7,3 13,8 19,8 25,3 26,14; E black 16,16 11,9; e tox 11,15 2.6,2.2; e tox 21,15 2.6,2.2; l ink 11,14 11,16 .5; l ink 21,14 21,16 .5; p pink 15,19 17,19 16,20; E white 25,26 6; l red 24,23 27,23 27,26 24,26 24,23 .6; l red 27,26 26,30 .6',
    'Canción del Gato Apestoso': 'P black 4,18 5,10 9,14 13,14 17,10 18,18; E black 11,20 7,5.6; e tox 8.4,19 1.3; e tox 13.6,19 1.3; L pink 23,18 23,6 29,4 29,15 .9; E pink 21,18 2.6,2; E pink 27,15 2.6,2; l tox 4,6 6,4 8,6 10,4 .5; l tox 3,29 5,27 7,29 9,27 .5',
    # ---- angels
    'Aureola': 'E gold 16,14 13,6; e black 16,14 9,3.4; e yellow 12,9.4 4,.8; l gold 16,24 16,30 .6; l gold 9,23 6,28 .6; l gold 23,23 26,28 .6',
    'Manto Sagrado': 'P white 16,3 22,6 28,29 22,27 16,31 10,27 4,29 10,6; p blue 16,8 19,10 21,26 16,29 11,26 13,10; O gold 16,8 3 .9; l gold 11,12 9,25 .5; l gold 21,12 23,25 .5; e cyan 16,8 1.6',
    'Oblea': 'E paper 16,16 12; O gold 16,16 9 .5; l gold 16,10 16,22 .9; l gold 12,14 20,14 .9; e white 10,9 2',
    'Grial': 'P gold 5,4 27,4 24,14 19,18 13,18 8,14; e wine 16,5 10,2.2; L gold 16,18 16,26 1.6; E gold 16,28 8,2.4; e red 16,12 2; e blue 10,10 1.3; e blue 22,10 1.3; e gold 16,21 2.6',
    'Corazón Sagrado': 'S gold 16,17 15 12; H red 16,18 1.35; l white 11,13 13,12 1; L gold 16,2 16,9 .8; L gold 13,5 19,5 .8; p fire 13,11 14,7 16,9 18,6 19,11; l choc 8,18 24,20 .7',
    'Alas de Cera': 'P white 15,10 5,3 2,8 4,14 3,18 7,21 7,25 13,24 15,18; P white 17,10 27,3 30,8 28,14 29,18 25,21 25,25 19,24 17,18; l paper 13,12 5,8 .5; l paper 13,15 6,14 .5; l paper 19,12 27,8 .5; l paper 19,15 26,14 .5; T yellow 9,29 1.6; T yellow 24,29 1.4; L gold 16,8 16,24 1',
    # ---- demons
    'Pentagrama': 'O red 16,16 13 1.2; l red 16,4 9,26 .7; l red 16,4 23,26 .7; l red 9,26 28,12 .7; l red 23,26 4,12 .7; l red 4,12 28,12 .7; e fire 16,16 2; e fire 16,3 1.2',
    'Pacto Firmado': 'P paper 6,2 26,2 26,26 6,26; E paper 16,2 11,2; E paper 16,27 11,2.4; l choc 10,8 22,8 .4; l choc 10,11 22,11 .4; l choc 10,14 18,14 .4; l red 10,21 13,18 15,22 18,19 22,21 .7; E wine 23,25 4; S red 23,25 2.6 5 3.14; T red 9,24 1',
    'Cirio Negro': 'P black 11,12 21,12 21,28 11,28; p black 11,14 9,19 11,20; l grey 13,14 13,26 .6; L choc 16,12 16,9 .6; T red 16,6 3; t fire 16,6.6 1.7; E iron 16,29 9,2.4; p black 21,15 23,22 21,23',
    'Piedra de Azufre': 'P yellow 6,28 3,18 9,8 18,5 27,11 29,21 25,29; p orange 9,24 8,17 14,12 16,20; p fire 18,9 24,13 21,19 17,15; p red 12,28 18,20 26,23 24,29; e white 11,11 1.4; l red 17,3 16,0 .7; l red 23,5 25,1 .7; l red 10,5 8,2 .7',
    'Cabeza de Cabra': 'A bone 7,9 6 60,280 1.8; A bone 25,9 6 260,480 1.8; P bone 9,10 23,10 20,22 18,29 14,29 12,22; p ink 11,13 14,14 13,17; p ink 21,13 18,14 19,17; e ink 15,26 .9; e ink 17,26 .9; S red 16,12 2.4',
    'Mancha Oscura': 'P black 4,18 8,9 15,12 19,4 24,11 30,14 26,21 29,27 19,25 13,30 10,24; e purple 13,16 1.6; e purple 20,16 1.6; l purple 13,21 20,21 .5; e black 5,6 1.4; e black 27,5 1.6; e black 4,27 1.2',
    # ---- books
    'Manual de Travesuras': 'P red 6,3 25,3 27,5 27,29 8,29 6,27; r paper 8,27 26,28; r wine 6,3 8,27; E yellow 17,13 5.6; e ink 15,12 .9; e ink 19,12 .9; a ink 17,13 3 200,340 .5; l gold 12,22 23,22 .6; P green 17,4 13,0 21,0',
    'Pergamino Prohibido': 'P paper 7,6 25,6 25,26 7,26; E wood 16,5 13,2.6; E wood 16,27 13,2.6; e gold 3,5 1.6; e gold 29,5 1.6; e gold 3,27 1.6; e gold 29,27 1.6; P red 12,11 20,11 20,21 12,21; l paper 14,13 18,19 .7; l paper 18,13 14,19 .7',
    'Cancionero': 'P teal 5,4 27,4 27,29 5,29; r paper 8,7 24,26; l ink 9,11 23,11 .3; l ink 9,14 23,14 .3; l ink 9,20 23,20 .3; l ink 9,23 23,23 .3; e ink 13,15 1.6; l ink 14.4,15 14.4,9 .4; e ink 19,24 1.6; l ink 20.4,24 20.4,18 .4; r red 21,2 23,9',
    # ---- ninjas
    'Banda de la Aldea': 'L navy 1,14 8,13 24,13 31,16 2.6; L navy 28,17 31,26 1.4; P steel 8,9 24,9 24,19 8,19; e iron 10,11 .8; e iron 22,11 .8; e iron 10,17 .8; e iron 22,17 .8; p iron 16,10 18,14 16,18 14,14; l iron 13,14 19,14 .4',
    'Tazón de Fideos': 'P red 3,15 29,15 25,27 21,29 11,29 7,27; r gold 5,18 27,18; E white 16,15 13,3.6; e orange 16,15 11,2.6; l straw 8,15 12,14 16,16 20,14 24,15 .8; e white 20,13 2.4,1.6; e pink 20,13 1; L wood 18,13 28,1 .7; L wood 21,13 31,3 .7; r green 9,12 12,14',
    'Ojo Copiador': 'E white 16,16 13,10; e orange 16,16 7.4; e yellow 16,16 5.4; P paper 13,11 19,11 19,21 13,21; p red 16,13.4 18,16 16,18.6 14,16; e white 11,11 1.4; L choc 4,10 10,5 1; L choc 28,10 22,5 1',
    'Bomba de Humo': 'E navy 14,20 9; R iron 11,8 17,12; L straw 14,8 17,4 20,5 .8; S fire 21,5 3.4 4; e blue 10,16 2.2; E grey 25,24 5; E grey 27,17 3.6; E grey 22,28 3.4; e white 24,22 1.8',
    'Pesas en los Tobillos': 'R orange 3,6 13,27; r green 5,8 11,13; r green 5,15 11,20; r iron 3,22 13,23; R orange 19,6 29,27; r green 21,8 27,13; r green 21,15 27,20; r iron 19,22 29,23; l white 5,9 5,12 .5; l white 21,9 21,12 .5; l stone 1,30 31,30 .7',
    # ---- robots
    'Pila de Nueve Voltios': 'R iron 7,8 25,30; r gold 7,8 25,14; R steel 10,3 14,8; R brass 18,3 23,8; p yellow 18,15 11,23 16,23 13,30 22,21 17,21 20,15; l white 9,16 9,28 .5',
    'Brazo Doblador': 'L steel 3,27 11,27 17,20 16,11 3; l iron 7,25 7,29 .5; l iron 12,24 14,28 .5; l iron 14,19 19,20 .5; E steel 17,8 4.4; P steel 13,6 9,1 13,0 16,5; P steel 20,5 23,0 27,2 22,8; e white 15.6,7 1.2',
    'Antena Torcida': 'L steel 16,28 15,18 21,13 17,8 19,4 1; E red 19,3 2.8; e white 18,2 1; P iron 8,31 10,26 22,26 24,31; A cyan 19,3 7 -30,50 .6; A cyan 19,3 10 -25,45 .6; A cyan 19,3 7 130,210 .6; A cyan 19,3 10 135,205 .6',
    'Cápsula de Mil Años': 'P steel 9,4 23,4 25,28 7,28; E steel 16,4 7,2.4; E iron 16,29 11,2.4; p cyan 11,8 21,8 22,24 10,24; e white 16,12 2.4; p white 13,15 19,15 19,23 13,23; l ice 12,9 11,22 .6; e red 16,2.6 1; l ice 4,10 2,8 .5; l ice 28,10 30,8 .5',
    'Barra de Uranio': 'P tox 11,2 21,2 21,30 11,30; R iron 9,1 23,5; R iron 9,27 23,31; l white 14,7 14,25 1; E yellow 16,16 5; p ink 16,16 13.4,12 18.6,12; p ink 16,16 20.6,17 18.4,20.6; p ink 16,16 11.4,17 13.6,20.6; l tox 6,10 3,8 .6; l tox 26,10 29,8 .6; l tox 5,20 2,21 .6; l tox 27,20 30,21 .6',
    # ---- pirates
    'Cartel de Recompensa': 'P paper 5,2 27,3 26,29 24,28 21,30 6,29; l choc 9,6 23,6 .9; R brass 9,9 22,20; E dark 15.5,13 3; p dark 10,21 11,16 20,16 21,21; l choc 9,23 23,23 .8; e gold 11,26 1.3; l choc 14,26 22,26 .6; e red 16,2 1.3',
    'Sombrero de Paja': 'E straw 16,20 14.6,6; E straw 16,13 8,8; r blue 8,15 24,18; e blue 16,18 8,1.6; l straw 11,8 14,12 .5; l straw 21,8 18,12 .5; l choc 6,22 14,24 .4; l choc 18,24 26,22 .4',
    'Brújula del Gran Mar': 'E glass 16,15 11; e navy 16,18 9,6.6; O brass 16,15 11 1.4; p red 16,15 22,9 17.6,16.6; p white 16,15 10,21 14.4,13.4; e gold 16,15 1.4; R wood 9,26 23,30; l white 9,10 11,8 .8; l blue 10,20 22,20 .4',
    'Fruta del Mar': 'E purple 16,19 11,10; a pink 11,16 2.4 0,300 .7; a pink 19,15 2.4 0,300 .7; a pink 15,23 2.4 0,300 .7; a pink 23,21 2 0,300 .7; L green 16,9 15,5 19,3 1.1; P green 19,4 26,1 27,6 21,8',
    'Mapa del Tesoro': 'P paper 3,6 11,3 20,6 29,3 29,26 20,29 11,26 3,29; l straw 11,4 11,26 .4; l straw 20,6 20,28 .4; l choc 6,23 8,19 .5; l choc 10,17 13,18 .5; l choc 15,16 18,13 .5; X red 23,11 4 1; p green 6,9 9,8 8,13; e blue 15,23 2.4,1.4',
    'El Gran Tesoro': 'E gold 16,26 14,5; E gold 10,21 6,4; E gold 21,20 7,5; E gold 15,16 6,4.6; P gold 9,13 8,5 12,9 15,3 18,9 22,5 21,13; e red 15,11.4 1.3; e yellow 8,20 1.6; e yellow 22,18 1.8; e yellow 15,24 2; T cyan 27,18 2; T red 4,22 1.7',
    'Cabeza de Jefe': 'L wood 2,29 30,29 1.4; P bone 7,17 7,9 12,5 20,5 25,9 25,17 21,20 21,25 11,25 11,20; e ink 12,14 2.6; e ink 20,14 2.6; e red 12,14 1; e red 20,14 1; p ink 16,17 17.4,20 14.6,20; l ink 14,22 14,25 .4; l ink 18,22 18,25 .4; P gold 8,6 7,0 12,3 16,-1 20,3 25,0 24,6; r gold 8,6 24,7',
    # ---- gluttons
    'Rosquilla Rosa': 'O orange 16,17 8 5; O pink 16,16 8 4; l white 9,10 11,11 .5; l yellow 20,8 22,9 .5; l cyan 24,17 24,19 .5; l white 8,18 9,20 .5; l green 14,24 16,24 .5; l yellow 10,14 9,13 .5; l cyan 20,23 22,22 .5; l green 15,7 16,8 .5',
    'Lata sin Marca': 'R steel 8,6 24,28; E steel 16,28 8.5,2.4; E steel 16,6 8.5,2.6; e iron 16,6 6,1.6; r grey 8,11 24,23; l white 10,9 10,26 .7; l iron 14,14 18,14 .8; l iron 18,14 18,17 16,18 .8; e iron 16,21 .9',
    'Champiñón Mágico': 'P paper 11,16 21,16 23,28 9,28; P purple 2,17 4,8 11,2 21,2 28,8 30,17; e yellow 10,9 2.6; e yellow 20,7 2; e yellow 24,13 2.2; e yellow 15,14 1.6; l ink 13,21 13,23 .7; l ink 19,21 19,23 .7',
    'Sándwich del Día Siguiente': 'P straw 3,14 6,7 26,7 29,14; e white 11,9 .7; e white 17,8.4 .7; e white 22,10 .7; P green 2,15 6,18 10,15 14,18 18,15 22,18 26,15 30,17 30,15 28,13 4,13; R choc 4,18 28,21; R red 5,22 27,23; P straw 3,24 29,24 27,29 5,29; L wood 16,0 16,7 .6; e green 16,1 1.6',
    'Palomitas': 'P white 7,13 25,13 22,30 10,30; p red 10,13 13,13 13,30 11,30; p red 17,13 20,13 19,30 16,30; E yellow 9,10 3.6; E paper 15,8 4; E yellow 21,9 4; E paper 25,12 2.6; E paper 11,5 2.6; E yellow 18,3 2.6; e white 14,7 1.4; e white 20,8 1.4',
    # ---- any hero, common and less so
    'Tirachinas de Bolsillo': 'L wood 16,30 16,18 1.8; L wood 16,18 8,8 1.8; L wood 16,18 24,8 1.8; L red 8,7 16,12 24,7 .7; E stone 16,11 2.6; r red 13,23 19,24',
    'Saxofón Azul': 'L blue 11,3 13,5 13,20 17,26 22,24 24,17 2.2; P blue 20,17 30,13 28,8 21,11; e navy 26,11 3.6,2.4; L gold 7,4 11,3 1; e gold 13,9 1.1; e gold 13,13 1.1; e gold 13,17 1.1; l cyan 11.6,7 11.6,18 .5',
    'Chupón': 'O cyan 16,24 5 1.2; P red 6,14 26,14 23,20 9,20; E red 16,16 11,4; P paper 13,13 13,8 12,4 16,2 20,4 19,8 19,13; e white 15,5 1.2; e cyan 16,19 2',
    'Semilla de Pena': 'P black 16,3 25,14 22,27 16,30 10,27 7,14; l iron 16,5 16,27 .5; p red 16,14 19,18 16,22 13,18; e fire 16,18 1.4; l grey 11,13 13,9 .6; p red 22,3 25,6 23,7; p red 7,4 10,3 8,7',
    'Máscara del Rebelde': 'P black 7,4 25,4 27,15 22,27 16,31 10,27 5,15; p grey 8,6 15,6 14,26 9,22; p ink 9,13 14,14 13,17 9,16; p ink 23,13 18,14 19,17 23,16; e red 11.6,15 .9; e red 20.4,15 .9; p gold 15,2 17,2 18,9 16,12 14,9; l gold 12,23 20,23 .5',
    'Caja de Karuta': 'P red 4,12 28,12 28,28 4,28; r gold 4,15 28,16; P paper 7,3 15,4 14,14 6,13; l choc 12,6 12,11 .4; l choc 9,6 9,10 .4; P paper 17,2 26,4 24,14 16,13; e red 21,7 2; p green 18,12 20,9 23,12; e gold 16,22 2.4',
    'Patito de Hule': 'E yellow 15,22 12,8; E yellow 20,11 7; P orange 25,10 31,11 30,14 25,14; e ink 21,9 1.1; e white 20.6,8.6 .5; p yellow 4,20 1,12 9,17; a orange 14,20 5 200,330 .6; e white 17,7 1.6',
    'Silbato de Hojalata': 'P steel 2,9 17,9 17,15 2,15; E steel 20,18 8.5; e iron 20,18 3.4; r ink 10,9 14,11; e white 16,13 1.6; O gold 28,11 2.4 .8; l red 28,8 26,1 .6; l white 4,11 9,11 .5',
    'Marcador': 'R iron 2,5 30,25; r black 5,9 14,21; r black 18,9 27,21; l red 7,11 12,11 12,19 7,19 7,11 .8; l red 20,11 25,11 .8; l red 25,11 25,19 .8; l red 20,15 25,15 .8; l red 20,11 20,15 .8; e yellow 16,13 .9; e yellow 16,17 .9; L iron 9,26 9,30 1; L iron 23,26 23,30 1',
    'Gafas Gruesas': 'O black 9,16 6 1.7; O black 23,16 6 1.7; L black 14,15 18,15 1.2; e glass 9,16 4.4; e glass 23,16 4.4; l white 7,14 9,12 .8; l white 21,14 23,12 .8; o cyan 9,16 2.4 .4; o cyan 23,16 2.4 .4; r white 15,14 17,16',
    'Huevo de Oro': 'E gold 16,17 9.5,12; e yellow 13,13 3.6,5; e white 12,11 1.4,2; S white 26,5 4 4; S white 5,24 3 4; l orange 20,24 23,19 .6',
    'Silbato de Vapor': 'P brass 9,10 21,10 21,26 9,26; r gold 8,14 22,15; r gold 8,22 22,23; P brass 12,4 18,4 18,10 12,10; R brass 12,26 18,31; L gold 21,12 28,9 .9; E white 25,3 3; E white 20,1 2; E white 29,6 2; l paper 11,12 11,20 .6',
    'Lámpara de Lectura': 'P green 4,13 8,4 24,4 28,13; e yellow 16,13.6 11,2; L gold 16,14 16,26 1.1; E gold 16,28 8,2.4; l lime 8,11 10,6 .7; L gold 21,14 21,19 .4; e gold 21,20 1; l yellow 8,17 6,21 .5; l yellow 25,17 27,21 .5',
    'Fila de Fichas': 'P black 2,14 9,12 11,28 4,30; e white 5.6,17 1; e white 8,16.4 1; e white 7,25 1; P black 10,9 17,9 17,27 10,27; e white 13.5,13 1; e white 13.5,18 1; e white 13.5,23 1; P black 20,4 28,8 24,24 17,21; e white 24,9 1; e white 21,18 1; l yellow 29,17 31,20 .6; l yellow 26,26 29,28 .6',
    'Brasero de Papel': 'P paper 5,16 27,16 23,28 9,28; l red 10,18 13,26 .5; l red 22,18 19,26 .5; T fire 16,13 5; t yellow 16,14 2.8; T fire 9,13 2.6; T fire 23,13 2.6; L choc 10,28 8,31 .8; L choc 22,28 24,31 .8',
    'Pesa Oxidada': 'P brass 6,14 26,14 29,30 3,30; O brass 16,9 5 1.6; e orange 10,20 2; e orange 22,26 2.4; e choc 18,18 1.4; l iron 12,22 12,27 .9; l iron 17,22 20,22 .8; l iron 17,22 17,24 20,25 19,27 17,27 .8',
    # ---- warrior
    'Escudo de Madera': 'P wood 4,4 28,4 28,16 16,30 4,16; l dark 11,5 11,23 .5; l dark 16,5 16,28 .5; l dark 21,5 21,23 .5; r iron 4,8 28,10; E iron 16,14 4; e steel 15,13 1.4; e iron 6,9 .8; e iron 26,9 .8',
    'Gotero de Sangre': 'E red 16,4 4.4,3.6; R steel 13,7 19,9; P glass 13,10 19,10 19,20 17,25 15,25 13,20; p red 14,15 18,15 18,20 16.6,24 15.4,24 14,20; l white 14,11 14,14 .4; T red 16,30 1.7; e white 14.6,3 1',
    'Botas de Recluta': 'P choc 4,4 12,4 12,20 18,23 18,29 4,29; P choc 17,2 25,2 25,18 31,21 31,27 18,27; r iron 4,28 18,30; r iron 18,26 31,28; l gold 7,8 11,8 .5; l gold 7,12 11,12 .5; l gold 20,6 24,6 .5; l gold 20,10 24,10 .5; p wood 4,4 12,4 12,6 4,6; p wood 17,2 25,2 25,4 17,4',
    'Lastre de Plomo': 'P iron 9,10 23,10 27,29 5,29; O iron 16,6 4 1.4; p steel 11,12 14,12 11,27 8,27; l gold 14,18 14,24 .8; l gold 14,24 19,24 .8; e yellow 25,6 1; e yellow 28,10 .8; e yellow 6,8 .8',
    'Amoladera Negra': 'E stone 15,15 11; e black 15,15 8; e stone 15,15 3; e steel 15,15 1.4; L wood 15,15 25,29 1.2; L wood 15,15 5,29 1.2; P steel 21,1 31,6 25,9 20,6; l fire 26,11 30,14 .6; l yellow 25,13 28,18 .6; l fire 29,9 31,9 .5',
    'Costra': 'P wine 5,17 9,7 18,5 27,10 28,21 20,28 9,26; p red 9,16 12,10 18,9 19,14; l black 8,20 13,17 16,21 22,18 .6; l black 15,8 18,12 24,13 .6; l black 13,24 18,25 .6; e pink 11,11 1.2',
    'Hebilla de Gigante': 'R choc 0,11 31,21; P gold 8,5 24,5 27,9 27,23 24,27 8,27 5,23 5,9; r choc 10,11 22,21; r black 11,12 21,20; L gold 5,16 20,16 1.3; e red 8,8 1.4; e red 24,8 1.4; e red 8,24 1.4; e red 24,24 1.4; e yellow 12,7 2,.7',
    'Corneta Abollada': 'P brass 22,8 31,3 31,25 22,20; L brass 3,12 22,14 1.8; A brass 13,17 6 180,360 1.4; l brass 7,14 7,17 1.2; l brass 19,14 19,17 1.2; E brass 2,12 1.6,2.4; e choc 26,16 2; l paper 9,11 20,12.4 .5; l red 13,23 12,29 .8; l red 14,23 16,28 .8',
    'Pulmón de Hierro': 'L iron 16,2 16,11 1.6; L iron 16,10 11,14 1.4; L iron 16,10 21,14 1.4; P iron 13,13 14,28 5,29 3,22 6,14 10,11; P iron 19,13 18,28 27,29 29,22 26,14 22,11; e steel 7,17 1; e steel 6,23 1; e steel 25,17 1; e steel 26,23 1; p cyan 10,18 12,17 12,25 9,25; p cyan 22,18 20,17 20,25 23,25',
    'Las Ocho Llaves': 'O gold 16,8 6 1.1; L red 11,12 7,24 .9; L orange 14,14 12,28 .9; L yellow 17,14 17,30 .9; L green 20,13 23,28 .9; L blue 22,11 28,23 .9; l red 7,24 10,25 .8; l orange 12,28 15,28 .8; l yellow 17,29 20,29 .8; l green 23,27 26,26 .8; l blue 28,22 30,20 .8',
    'Corazón de Yunque': 'P iron 2,17 7,14 30,14 30,19 21,21 20,25 24,30 8,30 12,25 11,21; l steel 8,15 29,15 .6; H red 17,8 .95; l white 14,5 15,4.4 .8; l fire 5,9 3,6 .6; l fire 28,9 31,7 .6',
    'Bomba de Sangre': 'P steel 5,14 20,14 20,29 5,29; p red 7,19 18,19 18,27 7,27; L iron 12,14 12,6 1.2; L iron 6,5 19,5 1.4; L brass 20,22 27,22 27,12 1.3; T red 27,9 2.6; e white 9,17 1; l steel 6,15 6,27 .5',
    'Espada de Dos Filos': 'P steel 16,1 20,6 19,20 13,20 12,6; l iron 16,4 16,19 .7; p red 12,6 13.4,6 14,20 13,20; p red 20,6 18.6,6 18,20 19,20; P gold 7,20 25,20 23,23 9,23; L wine 16,23 16,28 1.4; E gold 16,30 2',
    'Tricornio del General': 'P navy 1,17 8,6 16,9 24,6 31,17 24,21 16,18 8,21; l gold 2,17 9,20 16,17 23,20 30,17 .7; E gold 16,12 2.6; P red 24,6 27,0 31,3 27,8; e red 16,12 1.2; l gold 8,7 16,10 24,7 .4',
    'Falange': 'E gold 9,18 7; E gold 16,16 7.6; E gold 23,18 7; e red 9,18 4.4; e red 16,16 4.8; e red 23,18 4.4; e gold 9,18 1.4; e gold 16,16 1.6; e gold 23,18 1.4; L wood 7,31 7,3 .6; L wood 16,31 16,2 .6; L wood 25,31 25,3 .6; P steel 5,5 7,0 9,5; P steel 14,4 16,-1 18,4; P steel 23,5 25,0 27,5',
    'Sangre de Titán': 'P glass 12,3 20,3 20,10 27,20 24,29 8,29 5,20 12,10; p red 8,18 24,18 25,21 23,27 9,27 7,21; R wood 12,0 20,3; e fire 13,22 1.6; e fire 18,25 1.2; e fire 20,20 1; l white 9,20 13,12 .6; p gold 14,20 18,20 17,24 15,24',
    'Ira sin Fondo': 'P red 7,28 5,17 11,19 10,8 16,12 19,2 23,12 27,10 26,22 24,28; p fire 10,28 10,21 14,23 15,16 18,20 21,17 22,28; p black 12,28 13,24 19,24 20,28; e yellow 14,25 1; e yellow 18,25 1',
    'Red de Gladiador': 'L wood 28,31 22,20 1.1; O brass 14,13 12 1; l paper 5,6 23,20 .4; l paper 3,12 18,24 .4; l paper 10,2 26,14 .4; l paper 23,6 5,20 .4; l paper 26,12 10,24 .4; l paper 18,2 2,14 .4; e iron 14,1 1.4; e iron 2,13 1.4; e iron 14,25 1.4; e iron 26,13 1.4',
    'Mandoble Partido': 'P steel 3,4 9,1 17,11 14,15 11,13; P steel 15,17 20,14 23,20 19,23; l white 6,4 13,11 .5; P gold 14,24 25,18 27,20 16,27; L wine 22,24 26,29 1.4; E gold 27,31 1.8; l fire 17,13 20,10 .6; l fire 12,17 9,20 .6',
    'Bandera de la Victoria': 'L wood 7,1 7,31 1.2; P red 8,3 28,5 24,10 29,16 8,16; S gold 16,9.6 4; E gold 7,1 1.8; l wine 9,14 26,14 .5; P stone 1,31 4,27 11,27 14,31',
    'Bufanda Roja': 'L red 6,9 12,14 21,14 27,9 3; l pink 8,10 13,13 20,13 25,10 .5; P red 11,15 17,15 14,30 7,29; P red 17,15 22,15 26,27 20,29; l wine 9,25 14,26 .5; l wine 8,28 8,30 .5; l wine 11,29 11,31 .5; l wine 22,27 23,30 .5',
    # ---- mage
    'Varita de Cobre': 'L brass 5,29 21,11 1.4; l paper 7,26 19,12 .4; E orange 24,7 4.4; e yellow 23,6 2; l fire 28,1 30,-1 .6; l fire 30,8 32,8 .6; l fire 18,3 16,1 .6; l gold 6,28 9,25 1.2',
    'Anillo de Aprendiz': 'O brass 16,20 8.6 1.7; P cyan 12,10 16,4 20,10 16,13; l white 14,9 16,6 .5; l brass 11,12 13,14 1; l brass 21,12 19,14 1',
    'Bufanda de Lana': 'L blue 6,9 12,14 21,14 27,9 3; l white 8,8 10,14 .7; l white 15,12 15,16 .7; l white 22,12 24,9 .7; P blue 12,15 20,15 21,30 13,30; l white 13,19 20,19 .8; l white 13,24 21,24 .8; l navy 14,30 14,31 .4; l navy 17,30 17,31 .4; l navy 20,30 20,31 .4',
    'Frasco de Rocío': 'E glass 16,21 9,8; R glass 13,8 19,14; R wood 13,4 19,7; e blue 16,23 7,5; e cyan 13,20 1.6; e white 12,17 1.4; T cyan 25,8 1.8; T cyan 6,9 1.4; P green 16,4 9,0 8,4',
    'Esquirla de Espejo': 'P ice 8,3 20,1 26,14 17,31 6,20; p white 10,6 17,4 12,17 9,16; l blue 20,3 16,28 .4; l blue 8,19 25,14 .4; l steel 7,4 6,19 .5',
    'Reloj sin Agujas': 'E gold 16,17 12; e paper 16,17 9; e ink 16,10 .9; e ink 16,24 .9; e ink 9,17 .9; e ink 23,17 .9; e gold 16,17 1.4; R gold 14,1 18,5; O gold 16,2 3 .8; l steel 25,28 29,31 .5; l steel 28,25 31,26 .5',
    'Bola de Nieve de Cristal': 'E glass 16,14 11.5; p white 6,18 26,18 24,22 20,25 12,25 8,22; p green 16,8 21,19 11,19; e white 16,9 1; e white 10,10 .8; e white 21,11 .8; e white 23,15 .7; e white 9,14 .7; P wood 6,24 26,24 28,30 4,30; e white 10,7 1.8',
    'Sombrero de Tres Picos': 'E purple 16,26 14.5,4.4; P purple 6,24 4,6 11,15 16,1 21,15 28,6 26,24; r gold 7,21 25,23; e gold 4,6 1.6; e gold 16,1 1.6; e gold 28,6 1.6; e pink 14,14 1.4; S yellow 18,18 2.4',
    'Pagaré': 'P paper 3,7 29,7 29,25 3,25; l red 6,11 17,11 .7; l choc 6,15 20,15 .4; l choc 6,18 15,18 .4; T red 23,12 2.2; l red 17,22 20,20 22,22 26,20 .6; p black 0,24 6,21 9,24 6,28 0,30; p grey 1,25 5,23 6,24',
    'Tormenta Embotellada': 'P glass 11,3 21,3 21,10 26,16 26,29 6,29 6,16 11,10; R wood 11,0 21,3; e grey 12,16 4; e grey 18,14 4.4; e grey 21,18 3; p yellow 17,18 12,24 16,24 14,28 20,22 16,22; l cyan 9,22 8,26 .5; l cyan 23,22 22,26 .5; l white 8,18 8,24 .5',
    'Varita de Dos Puntas': 'L purple 9,23 23,9 1.5; E fire 26,6 4.2; e yellow 25,5 1.8; E blue 6,26 4.2; e cyan 5,25 1.8; l gold 14,16 18,18 .8; l gold 13,17 16,20 .6; l red 30,2 31,0 .5; l cyan 2,30 0,31 .5',
    'Hoja de Maná': 'P cyan 16,1 26,11 25,22 16,30 7,22 6,11; l blue 16,3 16,31 .8; l blue 16,12 10,9 .4; l blue 16,12 22,9 .4; l blue 16,19 9,16 .4; l blue 16,19 23,16 .4; e white 12,7 1.4',
    'Bola de Adivina': 'E purple 16,14 11.5; e pink 18,17 6,4.6; e white 11,8 2.6; e cyan 13,16 2,1.4; s white 20,11 2.6 4; P gold 7,24 25,24 28,30 4,30; r wine 7,27 25,28',
    'Dínamo': 'R iron 6,9 26,25; l brass 9,10 9,24 1; l brass 13,10 13,24 1; l brass 17,10 17,24 1; l brass 21,10 21,24 1; R steel 26,14 30,20; R steel 2,14 6,20; P iron 9,25 23,25 26,30 6,30; p yellow 18,-1 12,6 16,6 13,12 21,4 17,4; l cyan 24,5 28,3 .5; l cyan 7,5 4,3 .5',
    'Agujero Negro en un Frasco': 'P glass 11,3 21,3 21,9 27,16 27,29 5,29 5,16 11,9; R wood 11,0 21,3; e purple 16,20 9,5; e pink 16,20 6,3; e ink 16,20 3.6; l white 7,18 7,24 .5; e white 22,14 .7; e white 11,13 .7; e white 23,26 .7',
    'Reloj Congelado': 'E ice 16,16 13; e white 16,16 9.4; l blue 16,16 16,9 .7; l blue 16,16 21,18 .7; e blue 16,16 1.3; p ice 5,22 8,31 11,25; p ice 14,27 16,32 18,27; p ice 21,25 24,30 27,21; e white 9,8 2; l blue 16,7 16,7 .4; l blue 25,16 25,16 .4',
    'Marea de Maná': 'P blue 1,26 3,14 11,6 21,7 25,13 21,17 18,13 13,14 13,21 19,25 31,22 31,30 1,30; l cyan 4,18 11,9 20,9 .8; e white 22,8 1.8; e white 26,12 1.4; e white 17,5 1.4; T cyan 27,5 1.8; l cyan 8,25 14,28 .6',
    'Exponente': 'P pink 3,13 7,13 11,20 15,13 19,13 13,22 19,31 15,31 11,25 7,31 3,31 9,22; L yellow 21,4 27,4 27,8 22,13 28,13 1.1; S white 27,22 3.4 4; S white 5,6 2.6 4',
    'Mapa Estelar': 'P navy 3,5 29,5 29,27 3,27; E wood 2.5,16 1.8,13; E wood 29.5,16 1.8,13; s yellow 9,11 2.6 4; s yellow 16,20 2.6 4; s yellow 23,10 3.2 4; s white 22,22 2 4; l cyan 9,11 16,20 23,10 .3; l cyan 16,20 22,22 .3; e white 12,24 .6; e white 14,8 .6',
    'Línea de Maná': 'P stone 2,28 10,20 22,20 30,28 26,31 6,31; p cyan 13,31 15,22 14,12 17,2 18,12 17,22 19,31; l white 16,28 16,8 .6; E stone 7,18 3,4; E stone 25,18 3,4; l cyan 7,16 7,20 .6; l cyan 25,16 25,20 .6; e cyan 11,8 1; e cyan 22,6 1.2',
    'Mancha de Tinta': 'P black 5,20 4,12 10,8 14,3 20,7 27,8 28,17 25,25 17,29 9,27; e navy 13,13 3; e blue 11,11 1.2; e black 28,29 1.6; e black 3,28 1.4; e black 29,4 1.4; l black 23,26 24,31 .9',
    'Cetro de Estrella': 'L pink 6,30 18,15 1.3; S yellow 22,10 9; e white 20,7 1.6; l white 8,27 16,17 .4; E gold 18,15 1.8; e cyan 5,8 1; e cyan 9,4 1.4; e pink 29,22 1.2',
    # ---- rogue
    'Daga Oxidada': 'P steel 27,1 30,4 16,20 12,16; e orange 21,10 1.6; e brass 25,5 1.2; e orange 17,15 1.2; P brass 8,14 18,24 15,26 6,17; L choc 11,21 4,28 1.6; E brass 3,29 1.8; T tox 28,12 1.6; l tox 14,17 27,4 .4',
    'Botón de la Suerte': 'E green 16,16 12; O lime 16,16 9.6 .6; e ink 12.4,12.4 1.7; e ink 19.6,12.4 1.7; e ink 12.4,19.6 1.7; e ink 19.6,19.6 1.7; l white 12,12 20,20 .7; l white 20,12 12,20 .7; e white 9,8 1.4',
    'Faltriquera': 'P wine 6,12 26,12 28,27 23,30 9,30 4,27; L choc 2,8 30,8 1.4; p wine 6,12 7,8 25,8 26,12; R wine 8,12 24,18; e gold 16,17 1.8; E gold 24,24 3.4; e yellow 24,24 1.6; l gold 8,25 14,25 .5',
    'Zapatillas de Trapo': 'P purple 2,21 3,13 9,12 13,17 21,19 23,24 2,25; r white 2,25 23,27; P purple 9,11 10,4 16,3 20,8 28,10 31,15 10,16; r white 10,16 31,18; l white 6,15 9,18 .5; l white 14,6 17,9 .5; l grey 25,22 30,22 .5; l grey 26,25 31,25 .5',
    'Baraja Marcada': 'P red 9,6 27,9 24,29 6,26; P white 6,3 23,3 23,26 6,26; h red 14.5,14 .9; e red 9,6.6 1.2; e red 20,22.6 1.2; p tox 19,3 23,3 23,8; l ink 7,21 8,24 .4',
    'Dientes Postizos': 'P pink 3,10 8,5 24,5 29,10 28,15 4,15; r white 6,11 9,16; r white 11,12 14,17; r white 17,12 20,17; r white 22,11 25,16; P pink 4,21 28,21 27,27 22,30 10,30 5,27; r white 7,18 10,23; r white 12,19 15,23; r white 17,19 20,23; r white 22,18 25,23; l grey 30,17 31,20 .5; l grey 2,17 1,20 .5',
    'Anillo Hueco': 'O gold 16,21 8 2; P tox 9,11 11,5 21,5 23,11 20,14 12,14; p ink 12,8 20,8 19,12 13,12; p tox 13,10 19,10 18.4,12 13.6,12; P gold 21,5 28,0 30,3 23,8; T tox 16,17 1.2; l white 11,8 12,6 .5',
    'Carrete de Hilo': 'R wood 6,3 26,7; R wood 6,25 26,29; P purple 9,8 23,8 23,24 9,24; l pink 9,11 23,10 .4; l pink 9,14 23,13 .4; l pink 9,17 23,16 .4; l pink 9,20 23,19 .4; l pink 9,23 23,22 .4; l purple 23,22 29,24 30,31 .6; L steel 2,13 5,31 .5',
    'Doble Fondo': 'P choc 3,8 29,8 29,17 3,17; r black 6,10 26,14; r gold 3,8 29,9; P choc 4,18 28,18 28,28 4,28; r black 7,20 25,25; P white 13,12 20,14 17,26 10,24; h red 15,19 .5; r gold 14,28 18,30; l grey 8,12 8,13 .5',
    'Tragaperras': 'P red 4,5 25,5 25,31 4,31; P gold 4,5 7,0 22,0 25,5; r white 7,10 11,17; r white 13,10 16,17; r white 18,10 22,17; l red 8,12 10,12 9,16 .5; l red 13.6,12 15.6,12 14.6,16 .5; l red 19,12 21,12 20,16 .5; r gold 8,22 21,27; r black 9,24 20,26; L steel 26,18 29,8 1; E red 29,6 2.6; e yellow 14.5,3 1.4',
    'Velo de Sombra': 'P purple 4,4 28,4 26,14 29,24 24,30 19,25 15,31 11,25 6,29 3,22 6,14; l pink 9,6 8,24 .5; l pink 16,6 15,27 .5; l pink 22,6 24,26 .5; r dark 4,3 28,5; e white 12,14 1.1; e white 20,14 1.1',
    'Aceite de Serpiente': 'P green 11,9 21,9 25,15 25,29 7,29 7,15; R wood 12,3 20,8; P paper 8,17 24,17 24,26 8,26; l tox 11,24 14,20 17,23 20,19 1; e tox 21,19 1.3; e ink 21.4,18.6 .4; l lime 9,15 12,11 .6; T tox 28,8 1.6',
    'Carné del Mercado Negro': 'P black 3,7 29,7 29,26 3,26; r gold 3,10 29,11; R paper 6,13 13,22; E dark 9.6,16 2; p dark 7,22 8,19 11,19 12,22; l gold 16,15 26,15 .6; l grey 16,18 24,18 .4; l grey 16,21 22,21 .4; E red 25,23 3; x gold 25,23 1.6 .4',
    'Juego de Ganzúas': 'O iron 9,8 5 1.2; L steel 12,11 27,18 .9; l steel 27,18 29,15 .8; L steel 11,13 23,25 .9; l steel 23,25 26,23 .8; L steel 8,14 14,30 .9; l steel 14,30 17,29 .8; l white 14,12 24,17 .3; e gold 9,3 1.4',
    'Marioneta': 'L wood 4,3 28,3 1.1; L wood 16,1 16,6 .9; l white 5,4 9,20 .3; l white 27,4 23,20 .3; l white 16,6 16,10 .3; E skin 16,12 4; P red 11,17 21,17 22,25 10,25; L skin 11,18 8,22 .9; L skin 21,18 24,22 .9; L choc 13,25 12,31 1; L choc 19,25 20,31 1; e ink 14.6,12 .7; e ink 17.4,12 .7; l red 14.6,14 17.4,14 .4; P purple 11,9 21,9 17,4',
    'Manga Cargada': 'P purple 1,9 19,5 24,20 5,28; l pink 3,12 18,8 .6; P gold 17,5 22,4 27,19 22,21; P white 20,8 28,5 31,14 24,17; h red 25.6,11 .5; P white 23,16 30,17 28,26 21,24; e ink 25.4,20.6 1.6; l pink 8,24 20,18 .5',
    'La Mano Más Rápida': 'P skin 9,30 8,19 11,16 11,5 14,5 14,15 16,15 16,3 19,3 19,15 21,15 22,5 25,6 24,20 21,30; L skin 9,21 4,16 1.4; R purple 8,27 22,31; l yellow 28,5 31,3 .5; l yellow 28,11 32,11 .5; l yellow 27,17 31,19 .5; l white 12.4,6 12.4,14 .4',
    'Corona de Espinos Negros': 'O black 16,17 10.5 1.9; o tox 16,17 10.5 .5; P black 16,8 14,2 18,7; P black 25,12 30,7 26,14; P black 7,12 2,7 6,14; P black 26,21 31,25 24,23; P black 6,21 1,25 8,23; P black 16,26 14,32 18,27; T tox 16,17 2.6; e white 15,16 .8',
    'Lluvia de Acero': 'P steel 6,2 9,2 8.6,14 7.5,17 6.4,14; R gold 4,1 11,2; P steel 15,8 18,8 17.6,20 16.5,23 15.4,20; R gold 13,7 20,8; P steel 24,3 27,3 26.6,15 25.5,18 24.4,15; R gold 22,2 29,3; l cyan 7,20 7,24 .5; l cyan 16,26 16,30 .5; l cyan 25,21 25,25 .5; l cyan 11,13 11,16 .4; l cyan 21,14 21,17 .4',
    'Premio Gordo': 'E gold 16,25 13,5; E gold 9,20 5,3; E gold 23,20 5,3; P red 7,4 25,4 25,14 7,14; r white 9,6 13,12; r white 14,6 18,12; r white 19,6 23,12; l red 10,7 12,7 11,11 .5; l red 15,7 17,7 16,11 .5; l red 20,7 22,7 21,11 .5; e yellow 8,2 1; e yellow 16,1 1.3; e yellow 24,2 1; e yellow 12,24 1.6; e yellow 20,26 1.6',
    'Gremio de Ladrones': 'P purple 4,3 28,3 28,17 16,30 4,17; l gold 5,4 27,4 27,16 16,28 5,16 5,4 .6; L steel 9,8 21,22 1; L steel 23,8 11,22 1; e gold 16,15 2.6; l gold 21,22 23,24 1; l gold 11,22 9,24 1; e gold 16,7 1.2',
    'Dados en Cadena': 'P white 2,6 12,3 15,13 5,16; e ink 8.5,9.5 1.2; e ink 5.6,8 .9; e ink 11.4,11 .9; O iron 16,15 2.6 .8; O iron 19,18 2.6 .8; P red 18,19 28,17 30,27 20,29; e white 24,23 1; e white 21.4,21.6 1; e white 26.6,24.4 1; e white 26,19.6 1; e white 22,26.4 1',
}
ICONS = {name: (lambda c, text=text: kit.draw(c, text)) for name, text in A.items()}

if __name__ == '__main__':
    sys.exit(atlas.main(ICONS, __doc__, 'legend_relic_icons.py', 'legend_relics.png'))
