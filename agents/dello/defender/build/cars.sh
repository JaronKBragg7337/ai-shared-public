cd /c/Users/lilli/AI-Shared/agents/dello/defender
bash build/heavy.sh "dello: car look" env STAGE=1 W=900 H=560 timeout 120 node build/eye.mjs car at=street '[["front",[-68.9,-13.2,0.35],[-66,-17,-0.45],42],["rear",[-68.6,-21.6,0.3],[-66,-18,-0.4],42],["sedan",[-68.9,5.4,0.35],[-66,1.6,-0.45],42],["suv",[-71.4,-7.6,0.35],[-74,-11.3,-0.35],46]]' 21
bash build/heavy.sh "dello: car day" env STAGE=1 W=900 H=560 timeout 120 node build/eye.mjs card at=steps '[["a",[-68.6,-21.6,0.3],[-66,-18,-0.4],42],["b",[-49,-35.8,0.5],[-52.5,-32.65,-0.35],46],["c",[-20.8,-35.8,0.6],[-24.5,-32.65,-0.35],46],["d",[-29.5,-5.6,1.2],[-33.8,-9.6,-0.6],46]]' 10
python - <<'P'
from PIL import Image
F=['car_front','car_rear','car_sedan','car_suv','card_a','card_b','card_c','card_d']; S=Image.new('RGB',(4*462,2*290))
for i,f in enumerate(F): S.paste(Image.open(f'out/eye/{f}.jpg').resize((460,286)),((i%4)*462,(i//4)*290))
S.save('out/eye_car.jpg',quality=90)
P
