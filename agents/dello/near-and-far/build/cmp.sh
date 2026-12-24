timeout 80 node look.mjs ../out/v1.json 2>&1 | cut -c1-900; for n in wide two nora miles; do python sheet.py ../out/cmp_$n.jpg 450 ../out/cy_$n.png ../out/b_$n.png; done
