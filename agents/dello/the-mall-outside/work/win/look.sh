#!/bin/bash
# look.sh [only=Name,Name]  quick pictures of the rooms, straight from Blender
cd C:/Users/lilli/AI-Shared/agents/dello/the-mall-outside/build && WIN_OUT=C:/Users/lilli/AI-Shared/agents/dello/the-mall-outside/work/win/look/ "/c/Program Files/Blender Foundation/Blender 5.1/blender" -b --python mall_windows.py -- look "$1" > ../work/win/look.log 2>&1; grep -E "Error|line [0-9]|KIT|LOOK" ../work/win/look.log | tail -20
