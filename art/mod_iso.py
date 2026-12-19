import os
from PIL import Image
from iso import cube
RP='/home/claude/rp12/out/assets/dl47sredpower/textures/blocks/'
FA='/home/claude/fa12/out/assets/dl47sfarmers/textures/blocks/'
OUT='/home/claude/art/isoicons'; os.makedirs(OUT,exist_ok=True)
o=lambda p:Image.open(p)
M={}
for t in ('basic','advanced','ultimate'):
    cube(o(RP+f'top_{t}.png'),o(RP+'side.png'),height=6/16).save(f'{OUT}/solar_panel_{t}.png')
for t in ('small','medium','large'):
    cube(o(RP+f'tank_top_{t}.png'),o(RP+f'tank_side_{t}.png')).save(f'{OUT}/rf_tank_{t}.png')
for id,(t,s) in {'generator_wind':('wind_top','wind_side'),'generator_geothermal':('geo_top','geo_side'),'generator_bio':('bio_top','bio_side'),
    'generator_milk':('milk_top','milk_side'),'crusher':('crusher_top','crusher_side'),'repairer':('repairer_top','repairer_side'),
    'incubator':('incubator_top','incubator_side'),'charger':('charger_top','charger_side'),'mod_table':('mod_table_top','mod_table_side')}.items():
    cube(o(RP+t+'.png'),o(RP+s+'.png')).save(f'{OUT}/{id}.png')
for id in ('feeder','butcher','refinery','fuel_station','silo'):
    cube(o(FA+id+'_top.png'),o(FA+id+'_side.png')).save(f'{OUT}/{id}.png')
print('ok')
