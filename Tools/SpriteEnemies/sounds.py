"""The voices of the enemies of this folder, mixed from the sounds the game already has (no new recordings, no PixelLab).

    python sounds.py        needs numpy

Each blow layers two or three clips of other enemies at another pitch, with its own envelope and brightness, so none sounds like
the one it came from. Two takes of every blow and one death, like the rest: mono, 16 bits, 44.1 kHz, silent at both ends.
"""
import hashlib, os, wave
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); AUDIO = os.path.join(HERE, '..', '..', 'Assets', 'Resources', 'Game', 'Audio'); RATE = 44100
#  name: [(clip, pitch, gain, start in seconds, brightness 0 dull .. 1 as it is)], length, peak
VOICES = {
    'candle_attack': ([('Enemies/salamander_spit', .82, 1., 0, .8), ('Enemies/wraith_attack', 1.25, .5, .02, .5), ('Enemies/cinderling_attack', .9, .6, .06, 1.)], .9, .34),
    'candle_death': ([('Enemies/cinderling_death', .7, 1., 0, .9), ('Enemies/bellows_death', 1.5, .6, .1, .7), ('Enemies/slime_death', .8, .4, .25, .4)], 1.4, .32),
    'hand_attack': ([('Enemies/skeleton_attack', 1.2, .7, 0, .8), ('Enemies/leech_attack', 1.1, .8, .02, .6), ('gacha_coin_toss', 1.1, .8, .10, 1.)], .8, .34),
    'hand_flee': ([('Enemies/illusion_death', .8, .8, 0, .7), ('Enemies/bellows_blast', 1.3, .7, .02, .5), ('gacha_coin_toss', 1.3, .7, .15, 1.)], 1.2, .32),
    'hand_death': ([('Enemies/skeleton_death', 1.1, .8, 0, .8), ('Enemies/leech_death', 1.2, .8, .05, .6), ('gacha_coin_toss', .9, .7, .28, 1.)], 1.4, .32),
    'jellyfish_attack': ([('Enemies/tinkerer_spark', .9, 1., 0, 1.), ('Enemies/mirrorqueen_ray', 1.3, .5, .02, .9), ('Enemies/ooze_attack', 1.2, .5, .0, .6)], .8, .34),
    'jellyfish_death': ([('Enemies/tinkerer_spark', .6, .8, 0, .9), ('Enemies/ooze_death', 1.1, .9, .08, .7), ('Enemies/slime_death', 1.2, .5, .3, .7)], 1.5, .32),
    'voodoo_attack': ([('Enemies/scorpion_sting', 1.3, .8, 0, 1.), ('Enemies/duelist_fleche', 1.2, .7, .0, .8), ('Enemies/hag_voodoo', 1.1, .5, .04, .7)], .7, .34),
    'voodoo_cast': ([('Enemies/hag_voodoo', .8, 1., 0, .8), ('Enemies/scorpion_sting', .9, .6, .0, .8), ('Enemies/shade_rend', 1.2, .5, .06, .6)], 1.0, .34),
    'voodoo_death': ([('Enemies/zealot_death', 1.5, .6, 0, .6), ('Enemies/broodmother_death', 1.3, .7, .05, .4), ('Enemies/hag_death', 1.4, .5, .1, .7)], 1.4, .30),
    'snowman_attack': ([('Enemies/golem_attack', 1.15, .9, 0, .5), ('Enemies/frostwisp_icicles', .9, .5, .05, .9), ('Enemies/ooze_small_attack', .8, .6, .02, .5)], .9, .36),
    'snowman_death': ([('Enemies/golem_death', 1.2, .8, 0, .45), ('Enemies/frostwisp_death', .8, .6, .1, .9), ('Enemies/ooze_small_death', .7, .5, .3, .5)], 1.6, .32),
    'grimoire_attack': ([('Enemies/mimic_attack', 1.15, 1., 0, .8), ('Enemies/voidmage_attack', 1.2, .5, .02, .8), ('card_draw', .8, .7, .06, 1.)], .9, .34),
    'grimoire_death': ([('Enemies/mimic_death', 1.1, .8, 0, .7), ('Enemies/voidmage_death', .9, .6, .05, .8), ('card_draw', .7, .7, .2, 1.), ('card_draw', .9, .6, .45, 1.)], 1.6, .32),
    'glassgolem_attack': ([('Enemies/shard_attack', .7, .9, 0, 1.), ('Enemies/anvil_attack', 1.2, .7, .0, .7), ('Enemies/furnace_attack', 1.2, .5, .02, .6)], .9, .36),
    'glassgolem_death': ([('Enemies/mirrorqueen_shatter', .8, 1., .30, 1.), ('Enemies/shard_death', .7, .8, .34, 1.), ('Enemies/furnace_death', 1.3, .5, .0, .6)], 1.8, .34),
    'bombard_attack': ([('Enemies/bomb_explode', 1.05, 1., 0, .9), ('Enemies/colossus_hammer', .8, .7, .0, .6), ('Enemies/bellows_blast', .8, .5, .05, .6)], 1.2, .40),
    'bombard_death': ([('Enemies/bomb_explode', .75, 1., .30, .9), ('Enemies/anvil_death', .9, .7, .34, .8), ('Enemies/pyromancer_meteor', .9, .5, .0, .7)], 2.0, .38),
}
# the horde: name length peak | clip pitch gain start brightness | ... (enemies' clips, or a gacha one)
HORDE = '''
scarecrow_attack .8 .34 | executioner_attack 1.3 .7 0 .7 | crow_attack 1.1 .7 .03 .9 | larva_attack .8 .5 .05 .4
scarecrow_death 1.5 .30 | crow_death .9 .8 0 .8 | livingmail_death 1.3 .5 .1 .4 | broodmother_death 1.4 .5 .2 .4
totem_attack .9 .36 | golem_attack 1.3 .9 0 .6 | mimic_attack .8 .7 .02 .6 | skeleton_bash .9 .5 .06 .8
totem_death 1.7 .34 | golem_death 1.3 .8 0 .7 | mimic_death .8 .7 .15 .6 | skeleton_death .8 .6 .35 .7
cat_attack .7 .33 | wendigo_claws 1.5 .9 0 .9 | rat_attack .8 .7 .02 .8 | leech_attack 1.4 .4 0 .6
cat_death 1.3 .30 | rat_death .8 .8 0 .8 | wraith_death 1.5 .6 .15 .7 | wendigo_death 1.7 .5 .05 .6
plaguedoctor_attack .8 .34 | duelist_fleche .8 .8 0 .7 | viper_attack 1.1 .6 .03 .8 | skeleton_attack .8 .5 0 .7
plaguedoctor_heavy 1.1 .36 | hag_voodoo .8 .8 .04 .8 | bellows_attack 1.2 .7 .02 .6 | scorpion_spray .8 .7 .05 .9
plaguedoctor_cast 1.0 .32 | scorpion_spray 1. .8 0 .8 | smelter_splash 1.3 .6 .05 .5 | mycelid_spores 1. .6 .03 .7
plaguedoctor_death 1.7 .30 | zealot_death .8 .8 0 .7 | scorpion_death .9 .6 .2 .8 | hag_death .8 .5 .1 .5
oak_attack 1.0 .38 | troll_attack .8 .9 0 .6 | golem_attack .8 .8 .02 .4 | mimic_attack .6 .6 .04 .6
oak_heavy 1.2 .40 | serpent_constrict .8 .9 0 .6 | gravedigger_attack .7 .8 .04 .5 | slagcolossus_stomp .9 .7 .02 .5
oak_death 2.4 .38 | troll_death .7 .9 0 .5 | golem_death .7 .8 .3 .4 | mimic_death .5 .7 .6 .5
ferryman_attack .9 .34 | soulsmith_thrust .8 .7 0 .6 | toad_attack .8 .7 .03 .6 | wraith_attack .8 .5 0 .7
ferryman_death 1.7 .32 | wraith_death .7 .8 0 .7 | toad_death .8 .7 .25 .5 | mourner_death .9 .5 .1 .6
anglerfish_attack .8 .36 | mimic_attack 1.25 .8 0 .8 | serpent_attack 1.1 .8 .02 .8 | toad_tongue 1.1 .4 .05 .8
anglerfish_death 1.5 .32 | serpent_death 1.2 .8 0 .7 | slime_death .9 .7 .2 .6 | gacha_wobble .7 .3 .1 .8
siren_attack .8 .33 | wendigo_claws 1.2 .7 0 .9 | mourner_attack 1.2 .7 .02 .9 | slime_spit 1.2 .5 .05 .7
siren_death 1.7 .30 | mourner_wail 1.2 .7 0 .8 | slime_death 1.1 .7 .3 .6 | mirrorqueen_death 1.2 .4 .1 .8
tombturtle_attack .9 .37 | beetle_attack .7 .9 0 .7 | mimic_attack .9 .7 .02 .6 | golem_attack 1.1 .5 .03 .5
tombturtle_heavy 1.3 .40 | slagcolossus_stomp .8 1. 0 .5 | golem_attack .7 .8 .03 .5 | skeleton_death .9 .5 .12 .7
tombturtle_death 2.2 .36 | beetle_death .6 .9 0 .6 | golem_death .8 .8 .3 .5 | skeleton_death .7 .7 .6 .7
kraken_attack 1.0 .38 | serpent_tail .8 .9 0 .7 | ooze_attack .7 .8 .03 .6 | toad_attack .7 .6 .05 .5
kraken_heavy 1.3 .40 | serpent_constrict .7 .9 0 .6 | hydra_attack .8 .8 .03 .6 | slime_attack .6 .7 .08 .5
kraken_death 2.4 .38 | hydra_death .7 .9 0 .5 | serpent_death .7 .8 .3 .5 | ooze_death .6 .8 .7 .5
walrus_attack .9 .37 | minotaur_attack 1.1 .8 0 .6 | frostwisp_icicles .8 .7 .03 .9 | toad_attack .7 .5 .02 .5
walrus_death 1.6 .34 | toad_death .6 .9 0 .6 | minotaur_death 1.1 .7 .1 .5 | frostwisp_death .8 .5 .35 .9
hourglass_attack .8 .33 | larva_attack .8 .5 0 .5 | clockmaker_attack 1.2 .7 .02 .8 | smelter_splash 1.5 .7 .03 .8
hourglass_death 1.7 .32 | mirrorqueen_shatter 1.1 .9 .1 1. | clockmaker_death 1.2 .7 0 .7 | smelter_death 1.5 .5 .3 .7
frostowl_attack .8 .34 | gargoyle_dive 1.3 .8 0 .7 | crow_gouge .9 .7 .02 .8 | frostwisp_attack 1.1 .6 .03 .9
frostowl_death 1.5 .30 | crow_death .7 .8 0 .7 | bat_death .8 .6 .1 .6 | frostwisp_death 1. .6 .25 .9
bonemammoth_attack .9 .38 | bonehog_attack .7 .9 0 .7 | minotaur_attack .8 .7 .02 .5 | skeleton_bash .8 .6 .05 .7
bonemammoth_heavy 1.3 .42 | minotaur_charge .7 1. 0 .6 | beetle_ram .6 .8 .03 .6 | bonehog_quills .7 .5 .1 .7
bonemammoth_death 2.3 .38 | bonehog_death .6 .9 0 .6 | skeleton_death .6 .8 .3 .7 | golem_death .8 .7 .6 .5
oldwinter_attack 1.1 .38 | wendigo_attack .7 .8 0 .6 | golem_attack .8 .7 .03 .5 | lichking_touch .8 .7 .04 .9
oldwinter_heavy 1.6 .42 | lichking_blizzard .8 1. 0 .8 | frostdragon_breath .8 .8 .04 .7 | bellows_blast .7 .5 0 .5
oldwinter_death 2.5 .38 | wendigo_death .6 .8 0 .5 | lichking_death .8 .8 .2 .7 | mirrorqueen_shatter .7 .7 .9 .9
demondie_attack .7 .35 | skeleton_attack 1.4 .8 0 .9 | imp_fireball 1.1 .7 .04 .8 | anvil_clang 1.4 .3 .02 .7
demondie_cast .9 .38 | golem_attack 1.2 .8 0 .7 | skeleton_bash 1.2 .7 .02 .9 | imp_attack .8 .6 .05 .8
demondie_death 1.5 .33 | imp_death .8 .8 0 .8 | skeleton_death 1.4 .8 .2 .9 | bonehog_death 1.4 .4 .3 .8
djinn_attack .9 .34 | voidmage_attack 1. .7 0 .8 | bellows_blast 1.4 .6 .02 .6 | zealot_slash .9 .6 .03 .8
djinn_death 1.7 .32 | illusion_death .7 .8 0 .8 | voidmage_death 1.2 .7 .1 .8 | bellows_death 1.2 .6 .35 .6
ironcentipede_attack .8 .36 | automaton_attack 1.2 .8 0 .8 | scorpion_attack .9 .8 .02 .8 | emberhound_attack 1.2 .5 .04 .8
ironcentipede_rise 1.2 .40 | worm_attack .7 .9 0 .6 | automaton_attack .8 .8 .05 .7 | gravedigger_attack .8 .7 0 .5
ironcentipede_death 1.8 .34 | automaton_death 1.1 .9 0 .7 | scorpion_death .8 .7 .15 .7 | anvil_death 1.3 .5 .45 .8
hellengine_attack .9 .38 | anvil_attack .8 .9 0 .7 | automaton_attack .7 .7 .02 .6 | bellows_attack .9 .6 .05 .6
hellengine_heavy 1.7 .42 | slagcolossus_crush .8 1. .05 .7 | minotaur_charge .6 .8 0 .5 | furnace_blast .9 .7 .1 .7
hellengine_death 2.6 .40 | furnace_death .7 .9 0 .6 | automaton_death .6 .8 .3 .6 | bomb_explode .8 .8 .8 .7
bronzebull_attack 1.0 .39 | minotaur_attack .7 .8 0 .6 | anvil_clang .7 .7 .02 .7 | anvil_attack 1. .6 .04 .6
bronzebull_heavy 1.6 .42 | frostdragon_breath 1. .7 .04 .5 | furnace_blast .8 1. 0 .8 | pyromancer_attack .7 .7 .05 .7
bronzebull_death 2.5 .39 | minotaur_death .7 .8 0 .5 | anvil_death .6 .9 .4 .7 | furnace_death .9 .6 .7 .6
mannequin_attack .7 .34 | duelist_attack .9 .8 0 .9 | zealot_slash 1.2 .7 .02 .9 | skeleton_attack 1.1 .4 .05 .6
mannequin_death 1.4 .31 | skeleton_death 1.3 .8 .05 .5 | mimic_death 1.3 .6 .2 .5 | illusion_death 1. .4 0 .8
abyssswarm_attack .9 .34 | bat_attack 1.4 .8 0 .8 | larva_attack 1.5 .7 .04 .8 | leech_attack 1.3 .6 .08 .7
abyssswarm_death 1.6 .31 | bat_death 1.3 .8 0 .8 | larva_death 1.4 .7 .12 .8 | leech_death 1.3 .7 .3 .7
gelcube_attack .9 .36 | ooze_attack .8 .9 0 .7 | slime_attack .8 .8 .03 .7 | skeleton_attack .9 .3 .08 .5
gelcube_death 1.7 .33 | ooze_death .8 .9 0 .7 | ooze_split .8 .7 .2 .7 | skeleton_death 1.1 .4 .5 .7
fallenstar_attack .9 .37 | pyromancer_attack 1.2 .8 0 .9 | imp_fireball .8 .7 .03 .8 | shard_attack .9 .5 .04 1.
fallenstar_nova 2.0 .42 | bomb_explode .7 1. 0 .9 | pyromancer_meteor .7 .9 .03 .8 | mirrorqueen_shatter .8 .6 .2 1.
fallenstar_death 1.7 .34 | pyromancer_death 1.4 .6 0 .8 | shard_death .8 .8 .1 1. | cinderling_death .8 .6 .35 .8
taxdemon_attack .9 .37 | troll_attack 1.1 .7 0 .6 | gacha_coin_toss .9 .9 .02 1. | gacha_coin_slot 1. .7 .06 1.
taxdemon_heavy 1.2 .41 | slagcolossus_stomp .8 1. 0 .5 | troll_attack .7 .7 .02 .5 | gacha_coin_toss .7 .7 .12 1.
taxdemon_death 2.2 .36 | troll_death 1. .8 0 .6 | gacha_coin_toss .8 .8 .4 1. | gacha_coin_slot .8 .8 .7 1.
gorgon_attack .8 .35 | wendigo_claws 1. .8 0 .8 | viper_attack .9 .8 .02 .8 | serpent_attack 1.3 .4 .04 .7
gorgon_heavy 1.0 .39 | serpent_tail .9 1. 0 .7 | viper_attack .7 .7 .03 .7 | golem_attack 1. .5 .04 .4
gorgon_death 2.0 .34 | hag_death 1.1 .7 0 .7 | viper_death .7 .8 .15 .8 | golem_death 1.1 .7 .6 .6
obelisk_attack 1.1 .38 | mirrorqueen_ray .7 1. 0 .9 | voidmage_drain .8 .7 .02 .8 | sentinel_attack .8 .6 0 .7
obelisk_heavy 1.2 .42 | golem_attack .6 1. 0 .6 | sentinel_burst .8 .7 .03 .7 | slagcolossus_stomp .7 .7 0 .5
obelisk_death 2.3 .37 | sentinel_death .7 .9 0 .7 | voidmage_death .7 .8 .2 .7 | golem_death .7 .7 .6 .6
reaper_attack 1.0 .38 | executioner_attack .8 .9 0 .9 | wraith_attack .8 .8 .02 .7 | duelist_fleche .7 .5 0 .8
reaper_heavy 1.3 .41 | executioner_behead .9 1. 0 .8 | shade_rend .8 .8 .03 .8 | gravedigger_requiem .8 .5 .05 .6
reaper_death 2.6 .37 | wraith_death .6 .9 0 .6 | mourner_last .8 .7 .2 .6 | necromancer_death .8 .7 .5 .6
moon_attack 1.5 .42 | slagcolossus_crush .7 1. 0 .5 | golem_attack .6 .9 .02 .5 | pyromancer_meteor .7 .6 0 .6
moon_heavy 1.6 .41 | pyromancer_meteor 1. .9 0 .7 | shard_attack .7 .7 .05 .9 | golem_attack .9 .7 .12 .6
moon_death 2.8 .40 | golem_death .55 1. 0 .5 | mirrorqueen_death .7 .7 .3 .8 | slagcolossus_death .8 .8 .7 .6
oldgod_attack 1.1 .40 | golem_attack .7 .9 0 .5 | highpriest_attack .8 .8 .02 .7 | paladin_fury .8 .6 .03 .7
oldgod_heavy 1.4 .42 | slagcolossus_crush .9 1. 0 .7 | paladin_condemn .8 .8 .03 .8 | inquisitor_judgment .9 .5 .02 .8
oldgod_cast 1.3 .37 | inquisitor_judgment .8 1. 0 .8 | highpriest_call .8 .7 .02 .7 | clockmaker_chime .7 .5 .04 .8
oldgod_shield 1.3 .37 | inquisitor_judgment .9 1. 0 .8 | highpriest_call .9 .7 .02 .7 | clockmaker_chime .8 .5 .04 .8
oldgod_foot 1.3 .37 | inquisitor_judgment .7 1. 0 .8 | highpriest_call .7 .7 .02 .7 | clockmaker_chime .6 .5 .04 .8
oldgod_death 3.0 .40 | highpriest_death .7 .9 0 .6 | paladin_death .6 .8 .4 .6 | mirrorqueen_shatter .7 .7 1.0 .8
flytrap_attack .9 .35 | toad_tongue .8 .9 0 .7 | mimic_attack .9 .8 .04 .6 | viper_attack .8 .5 .02 .8
flytrap_cast .9 .32 | toad_attack .9 .8 0 .7 | larva_attack .8 .7 .03 .6 | ooze_attack 1.2 .4 .05 .6
flytrap_death 1.6 .32 | broodmother_death 1.3 .7 0 .5 | mimic_death .8 .6 .05 .6 | larva_death .7 .7 .3 .6
slotmachine_attack .9 .35 | anvil_clang 1.2 .7 0 .8 | automaton_attack 1.1 .7 .02 .7 | gacha_coin_toss 1. .8 .08 1.
slotmachine_death 1.9 .35 | automaton_death 1. .8 0 .7 | gacha_coin_slot .9 .8 .3 1. | gacha_coin_toss .8 .9 .6 1. | gacha_wobble .9 .7 .15 1.
chestcrab_attack .8 .34 | scorpion_attack .8 .9 0 .8 | skeleton_bash 1.2 .6 .03 .7 | beetle_attack .9 .6 .02 .7
chestcrab_death 1.7 .33 | beetle_death .7 .8 0 .7 | mimic_death .7 .7 .1 .6 | gacha_coin_toss .9 .9 .35 1.
cardjack_attack .7 .34 | duelist_fleche .9 .9 0 .9 | duelist_attack 1.1 .6 .02 .8 | soulsmith_thrust 1.2 .5 .02 .8
cardjack_cast .9 .33 | bat_attack 1.3 .8 0 .8 | duelist_attack 1.3 .5 .06 .8 | crow_attack 1.2 .4 .12 .7
cardjack_death 1.5 .31 | illusion_death 1. .8 0 .8 | mirrorqueen_shatter 1.4 .3 .2 .8 | bat_death 1.3 .6 .15 .7
ettin_attack 1.1 .40 | troll_attack .8 1. 0 .6 | slagcolossus_stomp .9 .7 .03 .5 | golem_attack .8 .6 .02 .5
ettin_heavy 1.4 .42 | slagcolossus_crush .9 1. 0 .6 | troll_attack .65 .8 0 .6 | golem_attack .65 .8 .04 .5
ettin_death 2.4 .38 | troll_death .8 1. 0 .6 | troll_death 1.05 .6 .25 .7 | slagcolossus_stomp .8 .8 1. .5
jackbox_attack .9 .36 | ooze_split 1.4 .5 0 .9 | mimic_attack 1.2 .8 .02 .7 | gacha_wobble 1.4 .7 .04 1. | rat_attack 1.2 .4 .05 .8
jackbox_cast 1.0 .34 | gacha_wobble 1.2 .9 0 1. | ooze_split 1.5 .5 .02 .9 | rat_attack 1.4 .5 .08 .8
jackbox_death 1.7 .33 | clockmaker_death 1.4 .7 0 .8 | gacha_wobble .8 .9 .2 1. | mourner_wail 1.6 .35 .1 .8
guillotine_attack 1.0 .40 | executioner_behead 1. 1. 0 .9 | anvil_clang .8 .6 .05 .7 | golem_attack 1.2 .5 .04 .5
guillotine_death 2.0 .36 | livingmail_death .8 .8 0 .7 | golem_death 1.1 .8 .3 .5 | anvil_death .8 .6 .5 .6
sphinx_attack 1.0 .38 | wendigo_claws .8 1. 0 .8 | minotaur_attack .9 .7 .02 .6 | shard_attack .8 .3 .04 .8
sphinx_heavy 1.3 .41 | gargoyle_dive .7 .9 0 .7 | golem_attack .7 1. .05 .5 | slagcolossus_stomp .9 .6 .05 .5
sphinx_death 2.4 .36 | golem_death .7 1. 0 .6 | highpriest_death .8 .6 .1 .6 | minotaur_death .8 .6 .3 .6
heart_attack .8 .37 | leech_attack .7 .9 0 .6 | slagcolossus_stomp 1.2 .5 0 .3 | hydra_attack 1. .5 .02 .6
heart_death 2.0 .34 | leech_death .7 .9 0 .6 | slagcolossus_stomp 1.1 .6 .4 .3 | slagcolossus_stomp .9 .5 .9 .3 | ooze_death .7 .6 .2 .5
inkdouble_attack .8 .35 | zealot_slash .9 .8 0 .8 | shade_rend 1.1 .7 .02 .7 | ooze_attack 1.1 .4 .02 .6
inkdouble_cast 1.0 .34 | ooze_split .9 .8 0 .7 | wraith_attack 1.1 .7 .03 .7 | zealot_slash 1.1 .5 .08 .8
inkdouble_death 1.7 .32 | wraith_death .9 .8 0 .7 | ooze_death .8 .8 .2 .6 | slime_death .7 .5 .5 .6
'''
for line in HORDE.strip().split('\n'):
    head, *parts = line.split(' | '); name, seconds, peak = head.split()
    VOICES[name] = ([((c if c.startswith('gacha') else 'Enemies/' + c),) + tuple(map(float, v)) for c, *v in (p.split() for p in parts)], float(seconds), float(peak))


def load(name, take):
    for t in (take, 0):
        p = os.path.join(AUDIO, *name.split('/')) + f'_{t}.wav'
        if os.path.exists(p):
            with wave.open(p) as w:
                assert (w.getnchannels(), w.getsampwidth(), w.getframerate()) == (1, 2, RATE), p; return np.frombuffer(w.readframes(w.getnframes()), '<i2').astype(np.float64) / 32768
    raise SystemExit('missing ' + name)


def pitched(x, k): n = int(len(x) / k); return np.interp(np.arange(n) * k, np.arange(len(x)), x)
def dull(x, b):                                                 # one pole low pass; b 1 leaves it as it is
    if b >= 1: return x
    a = .08 + .72 * b; y = np.empty_like(x); s = 0.
    for i, v in enumerate(x): s += a * (v - s); y[i] = s
    return y


def mix(layers, seconds, peak, take):
    out = np.zeros(int(RATE * seconds))
    for i, (clip, pitch, gain, start, bright) in enumerate(layers):
        x = load(clip, (take + i) % 2); x = dull(pitched(x, pitch * (1 + .05 * take * (-1) ** i)), bright); m = np.abs(x).max() or 1; at = int(start * RATE); x = x[:max(0, len(out) - at)]; out[at:at + len(x)] += x / m * gain
    n = len(out); out[:64] *= np.linspace(0, 1, 64); tail = int(.18 * RATE); out[-tail:] *= np.linspace(1, 0, tail) ** 1.5; out *= peak / (np.abs(out).max() or 1); out[0] = out[-1] = 0; return out


def main():
    like = open(os.path.join(AUDIO, 'Enemies', 'salamander_spit_0.wav.meta'), encoding='utf-8').read().split('\n')
    for name, (layers, seconds, peak) in VOICES.items():
        for take in range(1 if name.endswith('_death') else 2):
            path = os.path.join(AUDIO, 'Enemies', f'{name}_{take}.wav')
            with wave.open(path, 'wb') as w: w.setnchannels(1); w.setsampwidth(2); w.setframerate(RATE); w.writeframes((mix(layers, seconds, peak, take) * 32767).round().astype('<i2').tobytes())
            if not os.path.exists(path + '.meta'): like[1] = 'guid: ' + hashlib.md5(('sprite-enemies/' + os.path.basename(path)).encode()).hexdigest(); open(path + '.meta', 'w', encoding='utf-8', newline='\n').write('\n'.join(like))
    print(len(VOICES), 'voices')


if __name__ == '__main__': main()
