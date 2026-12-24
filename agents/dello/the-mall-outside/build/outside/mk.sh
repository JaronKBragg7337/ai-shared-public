#!/bin/bash
# rebuild the models (trees, cars)
cd "$(dirname "$0")" && "/c/Program Files/Blender Foundation/Blender 5.1/blender" -b --python o_models.py -- C:/Users/lilli/AI-Shared/agents/dello/the-mall-outside/work/m 2>&1 | grep -E "MODELS|WROTE|Error|error|line " | cut -c1-600
