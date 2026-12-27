# the hand-written part: what we say about each place, in our own words. Sizes in metres, years BC are minus.
# id | name | where | country | group | spot (outline id or lat,lon) | shape | height now | height new | base w x d | year | when, in words | who | our line | wiki page
T=r'''
djoser|Pyramid of Djoser|Saqqara|Egypt|EG|w33909574|step6|60|62|121x109|-2650|about 2650 BC|King Djoser|Egypt's first pyramid. It began as a flat tomb and kept growing until it had six steps. Imhotep gets the credit for the design.|Pyramid of Djoser
buried|Buried Pyramid|Saqqara|Egypt|EG|w102555364|stub|7|70|120x120|-2640|about 2640 BC|King Sekhemkhet|Never finished. It only got as high as its first step, and sand hid it until 1951.|Buried Pyramid
layer|Layer Pyramid|Zawyet el-Aryan|Egypt|EG|29.93282,31.16126|heap|17|45|84x84|-2630|about 2630 BC|Maybe King Khaba|Probably never finished. Its tilted layers of stone show how the early ones were put together.|Layer Pyramid
meidum|Meidum Pyramid|Meidum|Egypt|EG|w89034641|meidum|65|92|144x144|-2600|about 2600 BC|King Sneferu|Its smooth outside slid off, and what's left is a tower standing in its own rubble.|Meidum
seila|Seila Pyramid|Near the Fayum|Egypt|EG|w538770760|step3|7||26x26|-2600|about 2600 BC|King Sneferu|One of a string of small step pyramids along the Nile. No burial chamber has been found in them, and nobody is sure what they were for.|Pyramid of Seila
sinki|Sinki Pyramid|Near Abydos|Egypt|EG|26.15779,31.96638|heap|4||18x18|-2610|about 2600 BC|Maybe King Huni|A small step pyramid that was left before it was done. Its building ramps are still there.|Pyramid of Sinki
naqada|Naqada Pyramid|Nubt|Egypt|EG|25.97655,32.73297|heap|4||18x18|-2610|about 2600 BC|Maybe King Huni|One of the small step pyramids up and down the Nile.|Pyramid of Naqada
edfu|Edfu South Pyramid|Edfu|Egypt|EG|w538785554|heap|5||18x18|-2610|about 2600 BC|Maybe King Huni|People once left food offerings beside this little pyramid.|Edfu South Pyramid
eleph|Elephantine Pyramid|Elephantine Island|Egypt|EG|w554848964|heap|5||18x18|-2610|about 2600 BC|Maybe King Huni|A small granite step pyramid on an island in the Nile.|Elephantine
zawmaiy|Zawyet el-Maiyitin Pyramid|Near Minya|Egypt|EG|w1338271039|heap|5||22x22|-2610|about 2600 BC|Maybe King Huni|The only one of the small step pyramids on the east side of the Nile.|Zawyet el-Maiyitin
bent|Bent Pyramid|Dahshur|Egypt|EG|w39918834|bent|101|105|189x189|-2590|about 2590 BC|King Sneferu|The builders began steep, then changed to a gentler slope partway up. It still has more of its smooth outer stone than any other big pyramid.|Bent Pyramid
bentsat|Bent Pyramid's small partner|Dahshur|Egypt|EG|w39918838|smooth|26||53x53|-2590|about 2590 BC|King Sneferu|The little pyramid that goes with the Bent Pyramid.|Bent Pyramid
red|Red Pyramid|Dahshur|Egypt|EG|w39918835|smooth|104|105|220x220|-2580|about 2580 BC|King Sneferu|Egypt's first big pyramid with straight, smooth sides. After Meidum and the Bent Pyramid, this is the one that worked.|Red Pyramid
khufu|Great Pyramid of Giza|Giza|Egypt|EG|w4420397|smooth|138.5|146.6|230.3x230.3|-2560|about 2560 BC|King Khufu|About 2.3 million blocks. It was the tallest thing people had built for about 3,800 years.|Great Pyramid of Giza
g1a|Queen's Pyramid G1-a|Giza|Egypt|EG|w198032492|smooth||30.2|49x49|-2560|about 2560 BC|Family of King Khufu|One of three queens' pyramids beside the Great Pyramid.|Pyramid G1-a
g1b|Queen's Pyramid G1-b|Giza|Egypt|EG|w219797724|smooth||30|49x49|-2560|about 2560 BC|Family of King Khufu|One of three queens' pyramids beside the Great Pyramid.|Pyramid G1-b
g1c|Queen's Pyramid G1-c|Giza|Egypt|EG|w219797726|smooth||29.6|46x46|-2560|about 2560 BC|Family of King Khufu|One of three queens' pyramids beside the Great Pyramid.|Pyramid G1-c
djedefre|Pyramid of Djedefre|Abu Rawash|Egypt|EG|30.03222,31.07472|stub|11|67|106x106|-2550|about 2550 BC|King Djedefre|It stood on a hill higher than Giza. People carried its stone away for centuries, so only the bottom is left.|Pyramid of Djedefre
khafre|Pyramid of Khafre|Giza|Egypt|EG|w4420396|smoothcap|136.4|143.5|215.3x215.3|-2530|about 2530 BC|King Khafre|It looks taller than the Great Pyramid because it stands on higher ground. The smooth stone near the top is the original outside.|Pyramid of Khafre
menkaure|Pyramid of Menkaure|Giza|Egypt|EG|w4420398|smooth|61|65.5|102x104|-2510|about 2510 BC|King Menkaure|The small one of the big three. Its lowest rows were covered in red granite.|Pyramid of Menkaure
g3a|Queen's Pyramid G3-a|Giza|Egypt|EG|w25416060|smooth||28|44x44|-2510|about 2510 BC|Family of King Menkaure|The one of Menkaure's three small pyramids that was finished with smooth sides.|Pyramid G3-a
g3b|Queen's Pyramid G3-b|Giza|Egypt|EG|w25416067|step4|21||31x31|-2510|about 2510 BC|Family of King Menkaure|One of Menkaure's three small pyramids.|
g3c|Queen's Pyramid G3-c|Giza|Egypt|EG|w25416093|step4|21||31x31|-2510|about 2510 BC|Family of King Menkaure|One of Menkaure's three small pyramids.|
khent1|Tomb of Khentkaus I|Giza|Egypt|EG|w73174154|step2|17||45x45|-2500|about 2500 BC|Queen Khentkaus I|A two-step tomb cut partly from the solid rock.|Pyramid of Khentkaus I
unfnorth|Unfinished Northern Pyramid|Zawyet el-Aryan|Egypt|EG|29.94012,31.15156|pit|||200x200|-2530|about 2550 BC|Nobody is sure|They dug a giant pit for it and then stopped. It would have been one of the biggest.|Unfinished Northern Pyramid of Zawyet El Aryan
userkaf|Pyramid of Userkaf|Saqqara|Egypt|EG|w98441708|heap||49|73.3x73.3|-2490|about 2490 BC|King Userkaf|Its core was rough stone. Once the outside was taken, it slumped into a hill.|Pyramid of Userkaf
sahure|Pyramid of Sahure|Abusir|Egypt|EG|w48808535|heap||47|78.8x78.8|-2480|about 2480 BC|King Sahure|The first of the group of pyramids at Abusir.|Pyramid of Sahure
neferirk|Pyramid of Neferirkare|Abusir|Egypt|EG|w48808492|heap|54|72|105x105|-2460|about 2460 BC|King Neferirkare|The biggest at Abusir. It started as a step pyramid.|Pyramid of Neferirkare
neferefre|Unfinished Pyramid of Neferefre|Abusir|Egypt|EG|w98450488|stub|7||65x65|-2450|about 2450 BC|King Neferefre|The king died young, so they stopped after one step and made it into a different kind of tomb.|Pyramid of Neferefre
abusirn|Unfinished Pyramid, north Abusir|Abusir|Egypt|EG|29.89861,31.20167|pit|||100x100|-2455|about 2450 BC|Maybe King Shepseskare|Hardly started. Some experts think only weeks of work were done.|Unfinished Pyramid of Abusir
khent2|Pyramid of Khentkaus II|Abusir|Egypt|EG|29.89414,31.20250|heap|4|17|25x25|-2450|about 2450 BC|Queen Khentkaus II|A queen's pyramid beside Neferirkare's.|Pyramid of Khentkaus II
niuserre|Pyramid of Nyuserre|Abusir|Egypt|EG|w48808533|heap||51.7|78.9x78.9|-2430|about 2430 BC|King Nyuserre|Squeezed in between the others at Abusir.|Pyramid of Nyuserre
leps24|Lepsius 24|Abusir|Egypt|EG|29.89353,31.20286|heap|5|27|31x31|-2430|about 2430 BC|A queen|A queen's pyramid. The archaeologist Lepsius gave it number 24 on his list in the 1840s.|Lepsius XXIV
headless|Headless Pyramid|Saqqara|Egypt|EG|29.87556,31.22293|stub|3||52x52|-2410|about 2410 BC|King Menkauhor|Its top was already gone when it was mapped in the 1840s. Then sand hid it until 2008.|Headless Pyramid
djedkare|Pyramid of Djedkare Isesi|South Saqqara|Egypt|EG|w58169337|heap|24|52.5|78.8x78.8|-2380|about 2380 BC|King Djedkare Isesi|People nearby call it the sentinel, because it looks out over the valley.|Pyramid of Djedkare Isesi
unas|Pyramid of Unas|Saqqara|Egypt|EG|w98441709|heap|18|43|57.8x57.8|-2350|about 2350 BC|King Unas|The first one with the Pyramid Texts carved inside: spells to help the king in the next life.|Pyramid of Unas
teti|Pyramid of Teti|Saqqara|Egypt|EG|w41765792|heap||52.5|78.8x78.8|-2330|about 2330 BC|King Teti|From outside it's a small hill. Inside, the walls are covered in carved writing.|Pyramid of Teti
pepi1|Pyramid of Pepi I|South Saqqara|Egypt|EG|w102555367|stub|12|52.5|78.8x78.8|-2290|about 2290 BC|King Pepi I|The name of this pyramid, Men-nefer, is where the city name Memphis comes from.|Pyramid of Pepi I
merenre|Pyramid of Merenre|South Saqqara|Egypt|EG|29.85067,31.21536|heap||52.5|78.8x78.8|-2280|about 2280 BC|King Merenre|Badly ruined, but the carved writing inside survived.|Pyramid of Merenre
inenek|Pyramid of Inenek-Inti|South Saqqara|Egypt|EG|29.85360,31.21881|heap|4||22x22|-2290|about 2290 BC|Queen Inenek-Inti|One of several queens' pyramids around Pepi I's.|
ankh2|Pyramid of Ankhesenpepi II|South Saqqara|Egypt|EG|29.85318,31.21802|heap|3||31x31|-2280|about 2280 BC|Queen Ankhesenpepi II|The first queen known to have the Pyramid Texts carved in her tomb.|Pyramid of Ankhesenpepi II
ankh3|Pyramid of Ankhesenpepi III|South Saqqara|Egypt|EG|29.85367,31.21800|heap|2||15x15|-2270|about 2270 BC|Queen Ankhesenpepi III|A small queen's pyramid beside Pepi I's.|
reher|Pyramid of Reherishefnakht|South Saqqara|Egypt|EG|29.85389,31.21778|heap|2||13x13|-2040|about 2050 BC|Reherishefnakht, an official|A tiny one for a person who wasn't a king.|Pyramid of Reherishefnakht
pepi2|Pyramid of Pepi II|South Saqqara|Egypt|EG|w244850247|heap||52.5|78.8x78.8|-2200|about 2200 BC|King Pepi II|The last big pyramid of Egypt's Old Kingdom.|Pyramid of Pepi II
ibi|Pyramid of Ibi|South Saqqara|Egypt|EG|29.84167,31.21778|heap|3|21|31.5x31.5|-2170|about 2170 BC|King Ibi|Small, from hard times after the Old Kingdom fell apart.|Pyramid of Ibi
khui|Pyramid of Khui|Dara|Egypt|EG|27.30778,30.87167|stub|4||146x136|-2150|about 2150 BC|Maybe King Khui|Huge at the bottom, but nobody knows if it was going to be a pyramid or a flat tomb.|Pyramid of Khui
amen1|Pyramid of Amenemhat I|Lisht|Egypt|EG|w711889183|heap|20|55|84x84|-1970|about 1970 BC|King Amenemhat I|Some of its stones were taken from older pyramids, even from Giza.|Pyramid of Amenemhet I
sen1|Pyramid of Senusret I|Lisht|Egypt|EG|w83492628|heap||61.3|105x105|-1950|about 1950 BC|King Senusret I|It once had nine smaller pyramids around it.|Pyramid of Senusret I
white|White Pyramid|Dahshur|Egypt|EG|w73176950|stub|3||50x50|-1910|about 1910 BC|King Amenemhat II|Named for the white limestone chips lying where it used to be.|White Pyramid
sen2|Pyramid of Senusret II|El-Lahun|Egypt|EG|w89036414|mudheap|48|48.6|106x106|-1880|about 1880 BC|King Senusret II|Mud brick around a knob of natural rock. The town where its workers lived was found nearby.|El Lahun
sen3|Pyramid of Senusret III|Dahshur|Egypt|EG|w73177590|mudheap||78|105x105|-1850|about 1850 BC|King Senusret III|A mud-brick core that used to be covered in white limestone.|Pyramid of Senusret III
black|Black Pyramid|Dahshur|Egypt|EG|w39918837|mudtower||75|105x105|-1840|about 1840 BC|King Amenemhat III|Built too close to the water table. It started cracking, so the king had another one built at Hawara.|Black Pyramid
hawara|Hawara Pyramid|Hawara|Egypt|EG|w89036022|mudheap||58|105x100|-1820|about 1820 BC|King Amenemhat III|The temple beside it was so big that Greek visitors called it the Labyrinth.|Hawara
mazn|Northern Mazghuna Pyramid|Mazghuna|Egypt|EG|29.76750,31.22083|pit|||52x52|-1800|about 1800 BC|Nobody is sure|The part under the ground was finished. The pyramid on top never was.|Northern Mazghuna pyramid
mazs|Southern Mazghuna Pyramid|Mazghuna|Egypt|EG|29.76167,31.22083|pit|||52.5x52.5|-1800|about 1800 BC|Nobody is sure|Never finished, and there's no name in it.|Southern Mazghuna pyramid
qemau|Pyramid of Ameny Qemau|Dahshur|Egypt|EG|w73225566|stub|2|35|52x52|-1790|about 1790 BC|King Ameny Qemau|Found in 1957. Another ruined one was found close by in 2017.|Pyramid of Ameny Qemau
khendjer|Pyramid of Khendjer|South Saqqara|Egypt|EG|w1014594116|stub|1|37.4|52.5x52.5|-1760|about 1760 BC|King Khendjer|Pieces of its black granite capstone were found and put back together.|Pyramid of Khendjer
sssaq|Southern South Saqqara Pyramid|South Saqqara|Egypt|EG|w1014594115|pit|||78.8x78.8|-1750|about 1750 BC|Nobody is sure|Only the underground part was built. It had two burial rooms.|Southern South Saqqara pyramid
intef|Pyramid of Nubkheperre Intef|Luxor|Egypt|EG|w1571586711|heap|1|13|11x11|-1570|about 1570 BC|King Nubkheperre Intef|A small, steep mud-brick pyramid across the river from Karnak.|Nubkheperre Intef
ahmose|Pyramid of Ahmose|Abydos|Egypt|EG|26.17500,31.93778|heap|10|40|52.5x52.5|-1530|about 1530 BC|King Ahmose I|The last pyramid built for an Egyptian king in Egypt.|Pyramid of Ahmose
leps50|Lepsius 50|Dahshur|Egypt|EG|w73176348|heap|5||49x46|-1800|about 1800 BC|Nobody is sure|A ruined pyramid at Dahshur without a known owner.|

kurru1|Kurru 1|El-Kurru|Sudan|SD|w240874193|nubheap|10|35|51x51|-350|about 350 BC|A king of Kush|The biggest at El-Kurru. The burial rooms under it were left unfinished.|El-Kurru
taharqa|Pyramid of Taharqa|Nuri|Sudan|SD|w1283004961|nubheap|30|45|51.8x51.8|-664|about 664 BC|King Taharqa|The biggest pyramid in Sudan. Groundwater has filled the tombs at Nuri, so archaeologists have gone in with diving gear.|Nuri

uranu|White Temple platform|Uruk|Iraq|ME|31.32390,45.63680|zig1|13||50x46|-3500|about 3500 BC|People of Uruk|A temple on a tall platform, about 900 years older than Egypt's first pyramid. Ziggurats grew from ideas like this.|Anu Ziggurat and White Temple
sialk|Tepe Sialk|Kashan|Iran|ME|33.96890,51.40470|zigheap|15||60x55|-2900|about 2900 BC|People of Sialk|A worn mud-brick mound that many people call one of the oldest ziggurats. The date is still argued about.|Tepe Sialk
ur|Ziggurat of Ur|Ur|Iraq|ME|w1060285722|zig2|17|30|64x45|-2100|about 2100 BC|King Ur-Nammu|Built for the moon god Nanna. The bottom level you see was rebuilt in the 1980s.|Ziggurat of Ur
eridu|Ziggurat of Eridu|Eridu|Iraq|ME|w1420154972|zigheap|9||62x47|-2050|about 2050 BC|Kings of Ur|Under it, diggers found one temple on top of another, going back thousands of years.|Eridu
nippur|Ziggurat of Nippur|Nippur|Iraq|ME|32.12910,45.23290|zigheap|18||57x39|-2050|about 2050 BC|King Ur-Nammu|For Enlil, the top god of Sumer. The brick house on its summit was built by diggers in the 1800s.|Nippur
kish|Ziggurat of Kish|Kish|Iraq|ME|32.54030,44.60470|zigheap|15||60x60|-1750|about 1750 BC|King Hammurabi's time|What's left of the temple tower of one of the oldest cities.|Kish (Sumer)
sippar|Ziggurat of Sippar|Sippar|Iraq|ME|w553255974|zigheap|10||54x54|-1800|about 1800 BC|Kings of Babylon|For the sun god Shamash.|Sippar
durkur|Ziggurat of Dur-Kurigalzu|Near Baghdad|Iraq|ME|w331568741|zigtower|52|70|69x67|-1400|about 1400 BC|King Kurigalzu|You can still see the reed mats the builders laid between the bricks. The bottom level is rebuilt.|Dur-Kurigalzu
chogha|Chogha Zanbil|Khuzestan|Iran|ME|32.00830,48.52080|zig4|25|53|105x105|-1250|about 1250 BC|King Untash-Napirisha|The best kept ziggurat there is. A plane looking for oil spotted it in 1935.|Chogha Zanbil
haft|Haft Tepe|Khuzestan|Iran|ME|32.07890,48.32640|zigheap|8||40x40|-1400|about 1400 BC|Kings of Elam|Diggers found big temple platforms here that may have been ziggurats.|Haft Tepe
rimah|Tell al-Rimah|Near Sinjar|Iraq|ME|36.25710,42.44930|zigheap|25||50x50|-1800|about 1800 BC|Maybe King Shamshi-Adad|A temple with its tower joined onto the back.|Tell al-Rimah
assur|Ziggurat of Ashur|Assur|Iraq|ME|w1065548653|zigheap|25|60|60x60|-1800|about 1800 BC|Maybe King Shamshi-Adad|The big temple tower of the first Assyrian capital.|Assur
anuadad|Twin ziggurats of Anu and Adad|Assur|Iraq|ME|35.45890,43.25820|zigheap|5||36x36|-1130|about 1130 BC|King Ashur-resh-ishi|Two towers sharing one temple: one for the sky, one for storms.|Assur
nimrud|Ziggurat of Nimrud|Nimrud|Iraq|ME|36.10060,43.32750|stub|5|60|51x51|-870|about 870 BC|King Ashurnasirpal II|It stood for nearly 2,900 years. In 2016 it was bulldozed during the war with ISIS.|Nimrud
borsippa|Tongue Tower|Borsippa|Iraq|ME|w552082008|zigtower|47|70|82x82|-590|about 590 BC|King Nebuchadnezzar II|A fire so hot it melted bricks into glass. People used to think it was the Tower of Babel.|Borsippa
babel|Etemenanki|Babylon|Iraq|ME|w270483610|pit||91|91x91|-600|about 600 BC|Finished by King Nebuchadnezzar II|Probably the real story behind the Tower of Babel. Alexander the Great had it cleared away to rebuild it, then died.|Etemenanki
accoddi|Monte d'Accoddi|Sardinia|Italy|EU|40.79080,8.44890|zig1|6||38x38|-3800|about 3800 BC|People of the Ozieri culture|A stone platform with a long ramp. It's older than any pyramid in Egypt, and nothing else like it is known in Europe.|Monte d'Accoddi

caralmay|Pirámide Mayor|Caral|Peru|SA|w184350535|platform4|18||160x150|-2600|about 2600 BC|People of Caral|About as old as Egypt's first pyramids, on the other side of the world.|Caral
caralcen|Pirámide Central|Caral|Peru|SA|w551337979|platform3|15||120x90|-2600|about 2600 BC|People of Caral|One of six big pyramids around the plaza at Caral.|Caral
caralcan|Pirámide La Cantera|Caral|Peru|SA|w184350532|platform3|13||80x70|-2600|about 2600 BC|People of Caral|One of six big pyramids around the plaza at Caral.|Caral
caralmen|Pirámide Menor|Caral|Peru|SA|w184350533|platform3|9||55x50|-2600|about 2600 BC|People of Caral|One of six big pyramids around the plaza at Caral.|Caral
caralgal|Pirámide La Galería|Caral|Peru|SA|w184350531|platform3|17||75x70|-2600|about 2600 BC|People of Caral|One of six big pyramids around the plaza at Caral.|Caral
caralhua|Pirámide La Huanca|Caral|Peru|SA|w184350534|platform3|12||54x52|-2600|about 2600 BC|People of Caral|It faces a tall standing stone called the Huanca.|Caral
sechin|Sechín Bajo|Casma Valley|Peru|SA|-9.46470,-78.26500|platform2|16||180x120|-1800|about 1800 BC|People of Casma|A sunken round plaza found here is around 5,000 years old or more.|Sechin Bajo
cahuachi|Great Pyramid of Cahuachi|Nazca|Peru|SA|-14.81730,-75.11650|adobe5|28||110x100|300|about AD 300|The Nazca people|From the people who made the Nazca Lines. They built over natural hills.|Cahuachi
sol|Huaca del Sol|Trujillo|Peru|SA|w1313530088|adobeworn|41|50|230x140|450|about AD 450|The Moche people|More than 100 million mud bricks. Spanish treasure hunters turned a river into it and washed most of it away.|Huaca del Sol
luna|Huaca de la Luna|Trujillo|Peru|SA|-8.13500,-78.99140|adobe4|21||95x85|450|about AD 450|The Moche people|Its painted walls still have their color. Each new layer was built over the last one.|Huaca de la Luna
brujo|Huaca Cao Viejo|El Brujo|Peru|SA|-7.91500,-79.30550|adobe5|28||100x100|400|about AD 400|The Moche people|The tattooed Lady of Cao, a powerful woman, was found buried here in 2006.|El Brujo
rajada|Huaca Rajada|Sipán|Peru|SA|-6.80140,-79.60220|adobeworn|30||130x100|300|about AD 300|The Moche people|The Lord of Sipán was found here with his gold still around him.|Huaca Rajada
pucllana|Huaca Pucllana|Lima|Peru|SA|-12.11110,-77.03390|adobe5|22||110x60|500|about AD 500|The Lima culture|It's right in the middle of modern Lima. The bricks stand like books on a shelf, which helps in earthquakes.|Huaca Pucllana
huallam|Huaca Huallamarca|Lima|Peru|SA|r8608374|adobe3|19||95x55|300|about AD 300|The Lima culture|A smooth mud pyramid with apartment buildings all around it.|Huaca Huallamarca
maranga|Maranga pyramid|Lima|Peru|SA|w528020512|adobeworn|20||190x120|400|about AD 400|The Lima culture|One of a group of big mud pyramids by the Lima zoo.|Maranga, Lima
pachasun|Temple of the Sun|Pachacamac|Peru|SA|-12.25930,-76.90130|adobe5|30||150x120|1470|about AD 1470|The Inca|The Inca added this to a place people had been visiting for over 1,000 years.|Pachacamac
tucume|Túcume pyramids|Lambayeque|Peru|SA|-6.51580,-79.84420|adobeworn|30||250x100|1100|about AD 1100|The Lambayeque people|There are 26 big mud pyramids here around one hill.|Túcume
batan|Batán Grande|Lambayeque|Peru|SA|-6.47000,-79.79600|adobeworn|30||100x100|1000|about AD 1000|The Sicán people|A forest with pyramids in it.|Batán Grande
akapana|Akapana|Tiwanaku|Bolivia|SA|-16.55640,-68.67290|platform6|17||194x182|600|about AD 600|The people of Tiwanaku|A stepped pyramid about 3,850 meters above the sea.|Akapana
cochasqui|Cochasquí pyramids|Pichincha|Ecuador|SA|0.05670,-78.31030|mound|20||90x80|1200|about AD 1200|The Quitu-Cara people|Fifteen earth pyramids, some with long ramps, right by the equator.|Cochasquí

laventa|Great Pyramid of La Venta|Tabasco|Mexico|MX|w810104350|mound|33||128x114|-400|about 400 BC|The Olmec|An early one, made of packed clay. It's never been fully dug.|La Venta
cuicuilco|Cuicuilco|Mexico City|Mexico|MX|w26796832|round4|20|25|118x118|-400|about 400 BC|People of Cuicuilco|It's round. A volcano buried the town in lava.|Cuicuilco
danta|La Danta|El Mirador|Guatemala|MX|w799146212|danta|72||300x300|-200|about 200 BC|The Maya|One of the biggest pyramids on Earth by size, deep in the jungle. You have to hike for days or fly in.|La Danta
tigre|El Tigre|El Mirador|Guatemala|MX|w1350130079|meso6|55||138x136|-200|about 200 BC|The Maya|It faces La Danta across the lost city of El Mirador.|El Mirador
monos|Los Monos|El Mirador|Guatemala|MX|w1350130679|meso5|48||79x58|-200|about 200 BC|The Maya|The third giant at El Mirador.|El Mirador
sun|Pyramid of the Sun|Teotihuacan|Mexico|MX|r3373254|sun|65|71|225x222|200|about AD 200|The people of Teotihuacan|One of the biggest in the world. There's a tunnel under it. We don't know what its builders called themselves.|Pyramid of the Sun
moon|Pyramid of the Moon|Teotihuacan|Mexico|MX|w148480246|moon|43||156x130|250|about AD 250|The people of Teotihuacan|It lines up with the mountain behind it. It was built over and made bigger several times.|Pyramid of the Moon
feather|Temple of the Feathered Serpent|Teotihuacan|Mexico|MX|19.68180,-98.84610|meso6|20||65x65|200|about AD 200|The people of Teotihuacan|Carved snake heads stick out of its front.|Temple of the Feathered Serpent, Teotihuacan
cholula|Great Pyramid of Cholula|Puebla|Mexico|MX|w157402817|mound|55|66|400x400|-300|from about 300 BC to AD 800|People of Cholula|The biggest pyramid in the world by volume. It looks like a hill with a church on top, because the grass took it over.|Great Pyramid of Cholula
montalban|South Platform|Monte Albán|Mexico|MX|17.04180,-96.76800|meso4|40||130x120|300|about AD 300|The Zapotec|The builders flattened a whole mountaintop first.|Monte Albán
niches|Pyramid of the Niches|El Tajín|Mexico|MX|w173533084|niches|18||35x35|800|about AD 800|People of El Tajín|It has 365 square niches, one for each day of the year.|Pyramid of the Niches
tikal1|Temple I (Great Jaguar)|Tikal|Guatemala|MX|w157387708|tikal|47||34x30|732|about AD 732|King Jasaw Chan K'awiil|The king was buried under it with jade and jaguar skins.|Tikal Temple I
tikal2|Temple II (the Masks)|Tikal|Guatemala|MX|w157387707|tikal|38||38x37|700|about AD 700|King Jasaw Chan K'awiil|It faces Temple I across the plaza. It honors the king's wife.|Tikal Temple II
tikal3|Temple III|Tikal|Guatemala|MX|w157389712|tikal|55||38x35|810|about AD 810|The Maya|One of the last big pyramids built at Tikal.|Tikal Temple III
tikal4|Temple IV|Tikal|Guatemala|MX|w388519153|tikal|65||66x56|741|about AD 741|King Yik'in Chan K'awiil|The tallest at Tikal. Its view was used in the first Star Wars movie.|Tikal Temple IV
tikal5|Temple V|Tikal|Guatemala|MX|w157389700|tikal|57||54x50|600|about AD 600|The Maya|Very steep, with rounded corners.|Tikal Temple V
lostworld|Lost World Pyramid|Tikal|Guatemala|MX|w157389703|meso8|31||70x67|300|about AD 300|The Maya|Used for watching the sun rise through the year.|Mundo Perdido, Tikal
uaxactun|Uaxactun|Petén|Guatemala|MX|17.39360,-89.63450|meso3|8||24x24|-100|about 100 BC|The Maya|One of the first Maya buildings found lined up with the sunrise on the longest and shortest days.|Uaxactun
yaxha|Yaxha|Petén|Guatemala|MX|17.07750,-89.40250|tikal|30||35x35|700|about AD 700|The Maya|A Maya city between two lakes.|Yaxha
calakmul|Structure 2|Calakmul|Mexico|MX|w90913058|meso8|45|55|120x120|-300|from about 300 BC to AD 800|The Maya|From the top you can see over the jungle toward El Mirador.|Calakmul
becan|Structure 9|Becán|Mexico|MX|18.51740,-89.46740|meso7|32||50x50|700|about AD 700|The Maya|The tallest in a city with a moat around it.|Becan
edzna|Temple of the Five Floors|Edzná|Mexico|MX|w220973797|meso5|31||60x58|700|about AD 700|The Maya|Rooms on every level, like a pyramid and a palace in one.|Edzna
palenque|Temple of the Inscriptions|Palenque|Mexico|MX|w160083187|tikal|27||60x42|683|about AD 683|King Pakal|King Pakal's tomb was found deep inside it in 1952, under a secret stair.|Temple of the Inscriptions
tonina|Acropolis of Toniná|Chiapas|Mexico|MX|16.90220,-92.00950|meso7|75||160x120|700|about AD 700|The Maya|A whole hillside turned into seven levels of temples. The height counts the hill.|Toniná
yaxchilan|Yaxchilán|Chiapas|Mexico|MX|16.90000,-90.96670|tikal|15||30x25|750|about AD 750|The Maya|A city in a bend of the river. You get there by boat.|Yaxchilan
bonampak|Bonampak|Chiapas|Mexico|MX|16.70400,-91.06500|meso4|15||40x30|790|about AD 790|The Maya|Famous for rooms with painted walls that still show a Maya court.|Bonampak
xunan|El Castillo|Xunantunich|Belize|MX|w503599494|meso5|40||76x62|800|about AD 800|The Maya|You cross a river on a hand-cranked ferry to reach it.|Xunantunich
caana|Caana (Sky Place)|Caracol|Belize|MX|w638401145|meso5|43||105x95|650|about AD 650|The Maya|Still one of the tallest buildings in Belize.|Caracol
altunha|Temple of the Masonry Altars|Altun Ha|Belize|MX|w655445547|meso4|16||46x35|600|about AD 600|The Maya|A big carved jade head of the sun god was found inside.|Altun Ha
lamanai|High Temple|Lamanai|Belize|MX|17.76700,-88.65250|meso6|33||60x55|-100|about 100 BC|The Maya|People lived in this town for over 3,000 years.|Lamanai
nimli|Nim Li Punit|Toledo|Belize|MX|16.32160,-88.82420|meso4|12||30x25|700|about AD 700|The Maya|Small pyramids with some of the tallest carved stones in Belize.|Nim Li Punit
copan|Temple 26 and the great stairway|Copán|Honduras|MX|14.83830,-89.14100|meso5|30||56x47|755|about AD 755|Kings of Copán|Its stairway has the longest known Maya writing: over 2,000 signs.|Copán
yarumela|Yarumela|La Paz|Honduras|MX|14.36360,-87.64760|mound|20||60x60|-300|about 300 BC|The Lenca|One of the biggest old mounds in Honduras.|Yarumela
tazumal|Tazumal|Chalchuapa|El Salvador|MX|r6106395|meso6|24||57x46|600|about AD 600|The Maya|Part of it fell in 2004 and showed older pyramids hiding inside.|Tazumal
cihuatan|Cihuatán|Aguilares|El Salvador|MX|w376579720|meso5|18||56x51|950|about AD 950|People of Cihuatán|A big city that was burned after about 100 years.|Cihuatán
sanandres|San Andrés|La Libertad|El Salvador|MX|13.80060,-89.38940|meso3|15||45x45|700|about AD 700|The Maya|A Maya capital near Joya de Cerén, the village buried by a volcano.|San Andrés, El Salvador
kaminal|Kaminaljuyu|Guatemala City|Guatemala|MX|14.63280,-90.54910|mound|15||60x60|-200|about 200 BC|The Maya|Most of this old city is under Guatemala City now.|Kaminaljuyu
mixco|Mixco Viejo|Chimaltenango|Guatemala|MX|14.87170,-90.66420|meso4|8||20x20|1300|about AD 1300|The Maya|A mountain fortress with small twin pyramids.|Mixco Viejo
iximche|Iximche|Chimaltenango|Guatemala|MX|14.73580,-90.99620|meso4|10||25x25|1480|about AD 1480|The Kaqchikel Maya|A Maya capital that was still busy when the Spanish came.|Iximche
zaculeu|Zaculeu|Huehuetenango|Guatemala|MX|15.33380,-91.49270|meso7|12||30x30|1200|about AD 1200|The Mam Maya|Plastered white when it was repaired in the 1940s.|Zaculeu
dospilas|Dos Pilas|Petén|Guatemala|MX|16.44580,-90.29580|meso4|20||45x45|700|about AD 700|The Maya|People later tore stones off it to build a wall in a hurry.|Dos Pilas
quirigua|Quiriguá|Izabal|Guatemala|MX|15.26940,-89.04030|meso3|8||35x30|770|about AD 770|The Maya|A small city with the tallest carved Maya stone.|Quiriguá
kukulkan|El Castillo (Kukulcán)|Chichén Itzá|Mexico|MX|r3370923|kukul|30||55.3x55.3|1000|about AD 1000|The Maya|91 steps on each side plus the top makes 365. In spring and fall the shadow looks like a snake sliding down. There's a smaller pyramid inside it, and another inside that.|El Castillo, Chichen Itza
coba|Nohoch Mul|Cobá|Mexico|MX|w160632738|meso7|42||60x55|700|about AD 700|The Maya|One of the tallest pyramids in the Yucatán.|Coba
ekbalam|Acropolis of Ek' Balam|Yucatán|Mexico|MX|20.89160,-88.13620|meso6|29||146x55|800|about AD 800|The Maya|The doorway is a giant open mouth full of teeth.|Ek' Balam
kinich|Kinich Kakmó|Izamal|Mexico|MX|w27143006|meso5|34||200x180|500|about AD 500|The Maya|One of the biggest in Mexico by volume, with a town wrapped around it.|Izamal
itzamat|Itzamatul|Izamal|Mexico|MX|w216499925|meso4|21||72x63|500|about AD 500|The Maya|Another of the big ones in the town of Izamal.|Izamal
magician|Pyramid of the Magician|Uxmal|Mexico|MX|w161288117|magician|35||69x49|600|from about AD 600|The Maya|It has rounded sides. The story says a dwarf magician built it in one night.|Pyramid of the Magician
uxmalg|Great Pyramid of Uxmal|Uxmal|Mexico|MX|w161288111|meso8|30||80x80|850|about AD 850|The Maya|Only one side has been cleared. The rest is still a green hill.|Uxmal
acanceh|Acanceh|Yucatán|Mexico|MX|20.81330,-89.45240|meso4|11||32x32|400|about AD 400|The Maya|It stands on the town square next to a church.|Acanceh
chacch|Chacchoben Temple 1|Quintana Roo|Mexico|MX|19.00080,-88.23240|meso5|20||45x45|600|about AD 600|The Maya|A Maya temple in the forest near the coast.|Chacchoben
dzib|Temple of the Cormorants|Dzibanché|Mexico|MX|w587303333|meso5|28||35x30|500|about AD 500|The Maya|Home of the Snake Kings before they moved to Calakmul.|Dzibanche
comalc|Temple 1|Comalcalco|Mexico|MX|w157434225|meso8|20||64x62|700|about AD 700|The Maya|There was no good stone here, so the Maya baked bricks.|Comalcalco
canada|Cañada de la Virgen|Guanajuato|Mexico|MX|20.85810,-100.92830|meso5|15||45x45|750|about AD 750|The Otomi|Lined up with the sun and moon.|Cañada de la Virgen
cerrito|El Cerrito|Querétaro|Mexico|MX|20.55080,-100.44250|meso5|30||118x118|900|about AD 900|People of El Cerrito|It has a small castle on top that somebody built in the 1800s.|El Cerrito (archaeological site)
peralta|Peralta|Guanajuato|Mexico|MX|20.47140,-101.41640|meso4|20||130x130|600|about AD 600|People of the Bajío|A big double temple platform on the plains.|Peralta (Mesoamerican site)
guachi|La Iguana|Guachimontones|Mexico|MX|w409363832|round8|10||36x36|100|about AD 100|The Teuchitlán people|Round step pyramids with a pole hole in the middle. Dancers may have flown from the pole.|Los Guachimontones
tula|Pyramid B|Tula|Mexico|MX|w924526958|tula|10||38x38|950|about AD 950|The Toltec|Four stone warriors about 4.6 meters tall stand on top. They used to hold up a roof.|Tula (Mesoamerican site)
xochic|Xochicalco|Morelos|Mexico|MX|18.80390,-99.29590|meso4|15||40x40|700|about AD 700|People of Xochicalco|There's a cave here where the sun makes a beam of light for part of each year.|Xochicalco
flowers|Pyramid of the Flowers|Xochitécatl|Mexico|MX|w31974350|platform5|37||140x100|-700|from about 700 BC|People of Xochitécatl|Hundreds of small clay figures of women were found on its stairs.|Xochitecatl
spiral|Spiral Building|Xochitécatl|Mexico|MX|w31974353|round13|16||55x55|-700|from about 700 BC|People of Xochitécatl|Round, with a path that winds up around it.|Xochitecatl
cantona|Cantona|Puebla|Mexico|MX|19.55210,-97.48780|meso4|15||40x40|600|about AD 600|People of Cantona|A city built with no mortar at all, on top of old lava.|Cantona (Mesoamerican site)
tenayuca|Tenayuca|Mexico City area|Mexico|MX|w134564949|twin|19||62x50|1300|about AD 1300|The Chichimec, then the Aztec|A wall of 138 stone snakes goes around it.|Tenayuca
cecilia|Santa Cecilia Acatitlan|Mexico City area|Mexico|MX|w134568252|twin|8||27x17|1400|about AD 1400|The Aztec|Rebuilt so you can see what an Aztec temple looked like.|Santa Cecilia Acatitlan
templomay|Templo Mayor|Mexico City|Mexico|MX|w1423783282|stub|8|45|82x79|1487|about AD 1487|The Aztec|The heart of the Aztec capital. Electric workers found it again in 1978, right beside the cathedral.|Templo Mayor
tepoz|El Tepozteco|Tepoztlán|Mexico|MX|w554088620|meso3|10||18x17|1500|about AD 1500|The Aztec|A little temple on top of a cliff. It's a hard climb.|Tepozteco
teayo|Castillo de Teayo|Veracruz|Mexico|MX|w1134953593|meso3|13||24x24|1100|about AD 1100|The Huastec|It stands in the middle of the town square with its temple still on top.|Castillo de Teayo
ihuatzio|Ihuatzio|Michoacán|Mexico|MX|19.57810,-101.62220|meso8|15||45x40|1350|about AD 1350|The Purépecha|Two stepped pyramids side by side.|Ihuatzio (archaeological site)
quemada|Votive Pyramid|La Quemada|Mexico|MX|w465904995|smoothmex|10||17x17|600|about AD 600|People of La Quemada|Steep and nearly pointed, which is rare in Mexico.|La Quemada

monks|Monks Mound|Cahokia, Illinois|United States|NA|38.66070,-90.06210|mound|30||291x236|1100|about AD 1100|The people of Cahokia|The biggest pyramid north of Mexico, made of dirt carried in baskets. The base is about as big as the Great Pyramid's.|Monks Mound
povpoint|Mound A|Poverty Point, Louisiana|United States|NA|32.63670,-91.41140|mound|22||216x195|-1300|about 1300 BC|People of Poverty Point|A huge earth mound that may have gone up in only about three months.|Poverty Point
moundville|Mound B|Moundville, Alabama|United States|NA|33.00690,-87.63110|mound|18||60x60|1200|about AD 1200|The people of Moundville|Around it are over 20 more flat-topped mounds.|Moundville Archaeological Site
etowah|Mound A|Etowah, Georgia|United States|NA|w1071144074|mound|19||101x98|1300|about AD 1300|The people of Etowah|Muscogee (Creek) people today trace their history to places like this.|Etowah Indian Mounds
emerald|Emerald Mound|Near Natchez, Mississippi|United States|NA|31.63610,-91.24720|mound|11||235x133|1300|about AD 1300|Ancestors of the Natchez|The second biggest temple mound in the United States.|Emerald Mound site
kolomoki|Temple Mound|Kolomoki, Georgia|United States|NA|31.47150,-84.92940|mound|17||99x61|400|about AD 400|People of Kolomoki|One of the oldest big mound towns in the Southeast.|Kolomoki Mounds
spiro|Spiro Mounds|Spiro, Oklahoma|United States|NA|35.31190,-94.56860|mound|10||60x40|1200|about AD 1200|The Caddo and their neighbors|A burial mound here held carved shells and copper from all over North America.|Spiro Mounds
angel|Angel Mounds|Evansville, Indiana|United States|NA|37.94250,-87.45720|mound|13||125x100|1200|about AD 1200|The people of Angel Mounds|Indiana's own flat-topped mound town, right by the Ohio River.|Angel Mounds

cestius|Pyramid of Cestius|Rome|Italy|EU|w432946457|tomb|36.4||29.6x29.6|-15|about 15 BC|Gaius Cestius, a Roman|Rome went crazy for Egypt, and this man got a pyramid for his tomb. It was built in under 330 days.|Pyramid of Cestius
hellin|Pyramid of Hellinikon|Argos|Greece|EU|37.58730,22.67140|stub|3||9x7|-350|about 350 BC|Nobody is sure|Probably a small fort or watchtower. Its age gets argued about.|Pyramid of Hellinikon
couhard|Pierre de Couhard|Autun|France|EU|w80373512|tomb|23|33|21x21|80|about AD 80|Romans in Gaul|A Roman tomb that looks like a stack of rocks now.|Pyramid of Couhard
falicon|Falicon Pyramid|Near Nice|France|EU|43.74990,7.26040|stub|3|9|6.5x6.5|1804|early 1800s|Nobody is sure|A little pyramid right over the mouth of a cave.|Pyramid of Falicon
howard|Howard Mausoleum|County Wicklow|Ireland|EU|w969311637|tomb|9||10x10|1785|1785|Ralph Howard|A family tomb in an Irish churchyard.|
rapa|Rapa Pyramid|Masuria|Poland|EU|w173368173|tomb|16||10x10|1811|1811|The Farenheid family|A family tomb in the woods, once thought to keep bodies from decaying.|Pyramid in Rapa
auster|Pyramid of Austerlitz|Woudenberg|Netherlands|EU|w28275931|austerlitz|36||48x48|1804|1804|Soldiers of General Marmont|Bored soldiers built it out of dirt in 27 days.|Pyramid of Austerlitz
karls|Karlsruhe Pyramid|Karlsruhe|Germany|EU|w90034221|tomb|6.8||6x6|1825|1825|Built for the city's founder|It sits in the exact middle of the city.|Karlsruhe Pyramid
branitzw|Lake Pyramid|Branitz Park|Germany|EU|w148392309|mound|12||38x38|1857|1857|Prince Pückler|A garden prince had it built in a lake and was buried inside it.|Branitz Park
branitzl|Land Pyramid|Branitz Park|Germany|EU|w265767519|step5|10||29x29|1863|1863|Prince Pückler|A step pyramid made of dirt and grass.|Branitz Park
guimar|Pyramids of Güímar|Tenerife|Spain|EU|w154470971|platform5|12||40x32|1880|1800s|Probably farmers clearing stones|Thor Heyerdahl thought they were ancient. Digging found things from the 1800s under them.|Pyramids of Güímar
castel|Italian soldiers' pyramid|Puerto del Escudo|Spain|EU|w234136688|tomb|20||12x12|1938|1938|Italy|A burial pyramid from the Spanish Civil War, left empty now.|

qin|Tomb of the First Emperor|Xi'an|China|AS|34.38170,109.25390|mound|47|76|350x345|-210|about 210 BC|Qin Shi Huang|The Terracotta Army guards it. Nobody has opened the tomb itself.|Mausoleum of the First Qin Emperor
maoling|Maoling|Xianyang|China|AS|34.33810,108.56970|mound|46||222x217|-87|about 87 BC|Emperor Wu of Han|The biggest of the Han emperors' tombs.|Maoling
yangling|Yangling|Xianyang|China|AS|34.44380,108.94080|mound|32||168x168|-141|about 141 BC|Emperor Jing of Han|Thousands of clay people and animals were buried here, about a third of real size.|Han Yang Ling
changling|Changling|Xianyang|China|AS|34.43470,108.87660|mound|32||153x135|-195|about 195 BC|Emperor Gaozu of Han|The tomb of the first Han emperor, who was born a farmer.|Emperor Gaozu of Han
anling|Anling|Xianyang|China|AS|34.42290,108.84130|mound|28||170x140|-188|about 188 BC|Emperor Hui of Han|One of nine Han emperors' tombs in a line along the Wei River.|
pingling|Pingling|Xianyang|China|AS|34.36180,108.64010|mound|29||160x160|-74|about 74 BC|Emperor Zhao of Han|One of nine Han emperors' tombs in a line along the Wei River.|
yanlingc|Yanling|Xianyang|China|AS|w191757895|mound|31||173x173|-7|about 7 BC|Emperor Cheng of Han|One of nine Han emperors' tombs in a line along the Wei River.|
kangling|Kangling|Xianyang|China|AS|w191757901|mound|36||216x209|5|about AD 5|Emperor Ping of Han|One of nine Han emperors' tombs in a line along the Wei River.|
weiling|Weiling|Xianyang|China|AS|w191757896|mound|29||164x160|-33|about 33 BC|Emperor Yuan of Han|One of nine Han emperors' tombs in a line along the Wei River.|
yiling|Yiling|Xianyang|China|AS|w191757903|mound|30||165x165|-1|about 1 BC|Emperor Ai of Han|One of nine Han emperors' tombs in a line along the Wei River.|
duling|Duling|Xi'an|China|AS|34.18110,109.02230|mound|29||172x172|-49|about 49 BC|Emperor Xuan of Han|This one sits on high ground southeast of the city.|
general|Tomb of the General|Ji'an|China|AS|w249585692|step7|13||31.6x31.6|430|about AD 430|The kingdom of Goguryeo|Seven steps of huge cut granite, with big boulders leaning on it to hold it in.|Tomb of the General
seok3|Seokchon-dong Tomb 3|Seoul|South Korea|AS|w1108083866|step3|5||50x44|375|about AD 375|The kingdom of Baekje|A stone step tomb in a city park.|Seokchon-dong Ancient Tombs
tongmyong|Tomb of King Tongmyong|Pyongyang|North Korea|AS|38.89530,125.92300|mound|11||32x32|430|about AD 430|The kingdom of Goguryeo|North Korea rebuilt it in 1993.|Tomb of King Tongmyong
zuto|Zutō|Nara|Japan|AS|34.67720,135.83890|step7|10||32x32|767|AD 767|The monk Jitchū|A seven-step Buddhist tower of earth and stone. It's covered with small tiled roofs.|
doto|Dotō|Sakai|Japan|AS|34.53236,135.50948|step13|9||53x53|727|AD 727|The monk Gyōki|Thirteen steps covered in clay roof tiles. The names of people who helped are scratched into them.|
kohker|Prasat Thom|Koh Ker|Cambodia|AS|13.78380,104.53700|kohker|36||62x62|930|about AD 930|King Jayavarman IV|Seven steps in the jungle. It looks a lot like a Maya pyramid, but they never met.|Koh Ker
baksei|Baksei Chamkrong|Angkor|Cambodia|AS|13.43560,103.85920|khmer4|23||27x27|948|AD 948|Kings of Angkor|The name means the bird who shelters under its wings.|Baksei Chamkrong
bakong|Bakong|Roluos|Cambodia|AS|r10947570|khmer5|34||67x65|881|AD 881|King Indravarman I|The first big stone temple mountain at Angkor.|Bakong
bakheng|Phnom Bakheng|Angkor|Cambodia|AS|13.42395,103.85605|khmer5|30||76x76|900|about AD 900|King Yasovarman I|On top of a hill, and everybody goes there for the sunset.|Phnom Bakheng
prerup|Pre Rup|Angkor|Cambodia|AS|13.43480,103.92140|khmer3|35||50x50|961|AD 961|King Rajendravarman II|Brick and sandstone that turn orange in the evening.|Pre Rup
takeo|Ta Keo|Angkor|Cambodia|AS|13.44470,103.88200|khmer5|45||60x60|1000|about AD 1000|King Jayavarman V|Never finished. The story says lightning hit it and scared the builders off.|Ta Keo
phimean|Phimeanakas|Angkor|Cambodia|AS|13.44560,103.85580|khmer3|15||35x28|1000|about AD 1000|Kings of Angkor|A temple inside the old palace.|Phimeanakas
baphuon|Baphuon|Angkor|Cambodia|AS|13.44360,103.85580|khmer5|34||120x100|1060|about AD 1060|King Udayadityavarman II|It was taken apart into 300,000 stones to fix it, then the plans were lost in the war. It took until 2011 to finish the puzzle.|Baphuon
borob|Borobudur|Java|Indonesia|AS|-7.60800,110.20400|borobudur|35||118x118|825|about AD 825|The Shailendra kings|The biggest Buddhist temple in the world, with 504 Buddha statues.|Borobudur
sukuh|Candi Sukuh|Java|Indonesia|AS|w646444755|smoothflat|6||15x15|1437|AD 1437|The kingdom of Majapahit|People always say it looks Maya. It isn't.|Candi Sukuh

askia|Tomb of Askia|Gao|Mali|AF|16.28980,-0.04450|askia|17||17x15|1495|AD 1495|Emperor Askia Mohamed|A mud pyramid with wooden beams sticking out. People put new mud on it by hand to keep it up.|Tomb of Askia
pulem|Pulemelei Mound|Savai'i|Samoa|OC|-13.73500,-172.32420|platform2|12||65x60|1100|about AD 1100|People of Samoa|The biggest old mound in Polynesia, now covered in jungle.|Pulemelei Mound

louvre|Louvre Pyramid|Paris|France|MO|w375076234|glass|21.6||35.4x35.4|1989|1989|I. M. Pei|The front door of the museum. It has 673 panes of glass.|Louvre Pyramid
luxor|Luxor Hotel|Las Vegas, Nevada|United States|MO|36.09550,-115.17610|black|107||183x183|1993|1993|Veldon Simpson|The elevators go up at an angle. The light on top is one of the brightest beams on Earth.|Luxor Las Vegas
memphis|Memphis Pyramid|Memphis, Tennessee|United States|MO|w118647101|steel|98||180x180|1991|1991|City of Memphis|Named for the city in Egypt. It was an arena, and now it's a giant fishing and hunting store with a swamp inside.|Memphis Pyramid
walter|Walter Pyramid|Long Beach, California|United States|MO|w35452138|blue|55||105x105|1994|1994|Don Gibbs|A college arena. All four sides are the same shape.|Walter Pyramid
transam|Transamerica Pyramid|San Francisco, California|United States|MO|w24222973|spire|260||53x53|1972|1972|William Pereira|Its shape lets more sun reach the street.|Transamerica Pyramid
ryugyong|Ryugyong Hotel|Pyongyang|North Korea|MO|39.03670,125.73080|spire|330||160x160|1987|started in 1987|North Korea|105 floors, and no guest has ever stayed there.|Ryugyong Hotel
indy|The Pyramids|Indianapolis, Indiana|United States|MO|39.92008,-86.22096|indy|45||174x56|1972|1972|Kevin Roche|Three office buildings, 11 floors each, with two flat walls of concrete and two slanted walls of glass.|The Pyramids (Indianapolis)
tirana|Pyramid of Tirana|Tirana|Albania|MO|w174510408|tirana|21||78x78|1988|1988|Built for a dictator's museum|Kids used to slide down it. In 2023 it reopened with real stairs up the sides and free tech classes for teens.|Pyramid of Tirana
slovak|Slovak Radio Building|Bratislava|Slovakia|MO|48.15420,17.11420|upside|60||40x40|1983|1983|Štefan Svetko and team|It's upside down.|Slovak Radio Building
astana|Palace of Peace|Astana|Kazakhstan|MO|w166197368|steel|62||62x62|2006|2006|Norman Foster|Built as a meeting place for all religions. The top is stained glass with 130 doves.|Palace of Peace and Reconciliation
muttart|Muttart Conservatory|Edmonton|Canada|MO|53.53530,-113.47660|glass|24||26x26|1976|1976|Peter Hemingway|Four glass pyramids with a desert, a jungle and a garden inside.|Muttart Conservatory
summum|Summum Pyramid|Salt Lake City, Utah|United States|MO|w780254277|steel|8||12x12|1979|1979|The Summum group|They will mummify your pet here.|Summum
ballan|Ballandean Pyramid|Queensland|Australia|MO|-28.81480,151.85120|heap|15||30x30|1980|about 1980|A local landowner|7,500 tonnes of granite blocks left over from clearing a farm. Someone asked what to do with the rocks.|Ballandean Pyramid

antarctic|The Antarctic "pyramid"|Ellsworth Mountains|Antarctica|NT|-79.97750,-81.95889|peak|||||Shaped over millions of years|Ice, wind and frost|A real mountain about 1,265 meters high. From one side it's a neat pyramid. Go around it and you can see it's the end of a long ridge.|Ellsworth Mountains
visoc|Visočica hill|Visoko|Bosnia and Herzegovina|NT|43.97690,18.17610|hill|213|||||Rivers and folded rock|A man said in 2005 that it's the world's biggest pyramid. Geologists who checked say it's a natural hill. There is a real medieval fort on top.|Bosnian pyramid claims
yonaguni|Yonaguni Monument|Yonaguni Island|Japan|NT|24.43580,123.01140|sea||||||The sea|Giant flat steps under the water that divers love. Most geologists say the rock splits this way by itself. A few people think somebody helped.|Yonaguni Monument
shasta|Mount Shasta|California|United States|NT|41.40920,-122.19490|hill||||||A volcano|One of the four spots in the ring that's been going around online. It's a real volcano, last active about 3,000 years ago.|Mount Shasta
kailash|Mount Kailash|Tibet|China|NT|31.06720,81.31260|hill||||||Mountains being pushed up|Holy to four religions. Nobody is known to have climbed it, out of respect.|Mount Kailash
tusa|Cerro Tusa|Antioquia|Colombia|NT|5.96430,-75.77040|hill|457|||||An old volcano|One of the sharpest natural pyramids anywhere, all green.|Cerro Tusa
matter|Matterhorn|Alps|Switzerland and Italy|NT|45.97640,7.65860|hill||||||Glaciers|Ice carved it from every side, and that's how you get a point. The Antarctic peak formed the same way.|Matterhorn
padang|Gunung Padang|West Java|Indonesia|NT|-6.99390,107.05640|hill||||||A volcano, then people|People built stone terraces on this hill. A claim that there's a pyramid inside from 25,000 years ago was published, then withdrawn in 2024.|Gunung Padang
'''
GROUPS=dict(EG=['Egypt','#f2c14e'],SD=['Sudan','#ff8a4c'],ME=['Iraq and Iran','#e2708a'],MX=['Mexico and Central America','#5fd38d'],SA=['South America','#36c5c0'],NA=['North America mounds','#a4d65e'],AS=['Asia','#c08bff'],EU=['Europe','#7fb2ff'],AF=['Africa','#ffb199'],OC=['Pacific and Indian Ocean','#6fd6ff'],MO=['Modern','#e8eef7'],NT=["Looks like one, isn't",'#9aa7b5'])
