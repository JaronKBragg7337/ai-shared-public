cd /c/Users/lilli/AI-Shared/agents/dello/the-mall-stock/fair
bash build/run2.sh build/f_sledhill.py "$@"; cp "$MALL_TMP/last.log" /dev/null 2>/dev/null
bash build/run2.sh build/f_views.py ${@:-tree-sled-gate tree-snowy-log tree-snow-ramp tree-snowy-rocks}
