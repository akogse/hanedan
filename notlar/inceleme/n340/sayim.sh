cd C:/Users/User/AppData/Local/Temp/claude/s/046920413632/scratchpad
ALL=$(seq -s, 1 32),99,199
for hud in "" A B C; do for ekr in 667x375 844x390; do
  while [ -f kilit_bekle.txt ]; do sleep 30; done
  sh bot_kilit_al.sh kol-b >/dev/null 2>&1
  python -X utf8 -E k5/n340/olc.py "$hud" $ekr $ALL k5/n340/sayim_${hud:-cur}_$ekr.json > k5/n340/log_${hud:-cur}_$ekr.txt 2>&1
  sh bot_kilit_birak.sh kol-b >/dev/null 2>&1
done; done
echo BITTI > k5/n340/sayim_bitti.txt
