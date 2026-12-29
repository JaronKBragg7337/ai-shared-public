#!/bin/bash
# puts the finished set in the site folder in one go
W=C:/Users/lilli/AI-Shared/agents/dello/robo-dinos; for f in ground.jpg ground_s.jpg pad.jpg pad_s.jpg still.glb still_s.glb props.glb range.json; do cp "$W/worlds/test/range_next/$f" "$W/site/lab/robo-dino-look/assets/range/$f"; done; ls -la $W/site/lab/robo-dino-look/assets/range
