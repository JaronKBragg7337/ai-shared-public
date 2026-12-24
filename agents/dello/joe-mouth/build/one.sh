P=/c/Users/lilli/Projects/necklace-voices/.venv/Scripts/python.exe; export PYTHONIOENCODING=utf8; D=C:/Users/lilli/Projects/necklace-unreal/NewsAudio/2026-12-23
python build/mk.py && $P -W ignore build/try1.py $D | head -1 && $P -W ignore build/score.py $D
