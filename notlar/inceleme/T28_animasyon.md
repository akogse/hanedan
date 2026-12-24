# T28 animasyon bütünlüğü (araclar/anim_denetimi.py)

305 sayfa; bulgulu 39. "Alt oynama": karelerin en alt dolu pikseli arasındaki fark (px; ölüm/saldırıda doğal).

| animasyon | kare | sonuç | alt oynama |
|---|---|---|---|
| boss_garrik_olum | 20 | tamam | 11 |
| boss_garrik_saldiri | 18 | kesik kenar: 5 kare, en uzun 146 px (kare 7) | 1 |
| boss_garrik_yetenek | 20 | tamam | 3 |
| boss_garrik_yuru | 15 | tamam | 10 |
| boss_goblin_sefi_olum | 20 | kesik kenar: 7 kare, en uzun 84 px (kare 2) | 12 |
| boss_goblin_sefi_saldiri | 18 | kesik kenar: 10 kare, en uzun 99 px (kare 3) | 6 |
| boss_goblin_sefi_yetenek | 20 | kesik kenar: 5 kare, en uzun 50 px (kare 9) | 7 |
| boss_goblin_sefi_yuru | 14 | tamam | 13 |
| boss_haydut_yuzbasi_olum | 20 | kesik kenar: 1 kare, en uzun 36 px (kare 4) | 15 |
| boss_haydut_yuzbasi_saldiri | 18 | tamam | 1 |
| boss_haydut_yuzbasi_yetenek | 20 | tamam | 4 |
| boss_haydut_yuzbasi_yuru | 16 | tamam | 10 |
| boss_iskar_olum | 20 | kesik kenar: 2 kare, en uzun 53 px (kare 3) | 6 |
| boss_iskar_saldiri | 18 | kesik kenar: 6 kare, en uzun 133 px (kare 9) | 4 |
| boss_iskar_yetenek | 20 | kesik kenar: 18 kare, en uzun 335 px (kare 11) | 7 |
| boss_iskar_yuru | 20 | tamam | 5 |
| boss_kizil_haberci_yuru | 24 | tamam | 4 |
| boss_kizil_haberci_olum | 20 | tamam | 30 |
| boss_kizil_haberci_saldiri | 18 | tamam | 0 |
| boss_kizil_haberci_yetenek | 20 | tamam | 0 |
| boss_kemik_krali_olum | 20 | kesik kenar: 1 kare, en uzun 27 px (kare 12) | 12 |
| boss_kemik_krali_saldiri | 18 | tamam | 7 |
| boss_kemik_krali_yetenek | 20 | kesik kenar: 18 kare, en uzun 395 px (kare 10) | 4 |
| boss_kemik_krali_yuru | 24 | tamam | 7 |
| boss_ulu_kurt_olum | 20 | tamam | 12 |
| boss_ulu_kurt_saldiri | 18 | kesik kenar: 6 kare, en uzun 196 px (kare 6) | 25 |
| boss_ulu_kurt_yetenek | 20 | kesik kenar: 1 kare, en uzun 24 px (kare 3) | 4 |
| boss_ulu_kurt_yuru | 22 | tamam | 14 |
| dusman_ates_iblisi_olum | 20 | kesik kenar: 1 kare, en uzun 29 px (kare 12) | 3 |
| dusman_ates_iblisi_saldiri | 18 | tamam | 32 |
| dusman_ates_iblisi_yuru | 14 | tamam | 17 |
| dusman_bataklik_balcigi_olum | 20 | kesik kenar: 2 kare, en uzun 35 px (kare 8) | 36 |
| dusman_bataklik_balcigi_saldiri | 18 | tamam | 5 |
| dusman_bataklik_balcigi_yuru | 14 | tamam | 0 |
| dusman_buz_trolu_olum | 20 | tamam | 10 |
| dusman_buz_trolu_saldiri | 18 | kesik kenar: 6 kare, en uzun 89 px (kare 10) | 1 |
| dusman_buz_trolu_yuru | 15 | tamam | 7 |
| dusman_gargoyle_olum | 20 | kesik kenar: 4 kare, en uzun 53 px (kare 11) | 19 |
| dusman_gargoyle_saldiri | 18 | tamam | 15 |
| dusman_gargoyle_yuru | 18 | kesik kenar: 5 kare, en uzun 177 px (kare 6) | 12 |
| dusman_goblin_olum | 16 | tamam | 31 |
| dusman_goblin_saldiri | 16 | kesik kenar: 3 kare, en uzun 32 px (kare 7) | 0 |
| dusman_goblin_saman_olum | 20 | tamam | 9 |
| dusman_goblin_saman_saldiri | 18 | kesik kenar: 12 kare, en uzun 236 px (kare 12) | 5 |
| dusman_goblin_saman_yuru | 18 | kesik kenar: 1 kare, en uzun 26 px (kare 1) | 8 |
| dusman_goblin_yuru | 18 | tamam | 25 |
| dusman_hayalet_olum | 20 | kesik kenar: 4 kare, en uzun 111 px (kare 11) | 97 |
| dusman_hayalet_saldiri | 18 | tamam | 20 |
| dusman_hayalet_yuru | 24 | tamam | 8 |
| dusman_haydut_kalkan_olum | 20 | tamam | 15 |
| dusman_haydut_kalkan_saldiri | 18 | tamam | 0 |
| dusman_haydut_kalkan_yuru | 16 | tamam | 9 |
| dusman_haydut_zirhli_olum | 20 | kesik kenar: 2 kare, en uzun 61 px (kare 3) | 15 |
| dusman_haydut_zirhli_saldiri | 18 | kesik kenar: 4 kare, en uzun 67 px (kare 7) | 2 |
| dusman_haydut_zirhli_yuru | 17 | tamam | 7 |
| dusman_iskelet_olum | 20 | kesik kenar: 3 kare, en uzun 44 px (kare 4) | 13 |
| dusman_iskelet_saldiri | 18 | tamam | 3 |
| dusman_iskelet_yuru | 17 | kesik kenar: 1 kare, en uzun 28 px (kare 11) | 9 |
| dusman_kemik_dev_olum | 20 | tamam | 4 |
| dusman_kemik_dev_saldiri | 18 | kesik kenar: 2 kare, en uzun 39 px (kare 5) | 1 |
| dusman_kemik_dev_yuru | 24 | tamam | 13 |
| dusman_kos_olum | 20 | kesik kenar: 8 kare, en uzun 49 px (kare 15) | 17 |
| dusman_kos_saldiri | 18 | tamam | 0 |
| dusman_kos_yuru | 14 | tamam | 0 |
| dusman_kurt_olum | 20 | kesik kenar: 5 kare, en uzun 78 px (kare 16) | 27 |
| dusman_kurt_saldiri | 18 | tamam | 45 |
| dusman_kurt_yuru | 14 | tamam | 25 |
| dusman_kuzgun_olum | 20 | kesik kenar: 4 kare, en uzun 91 px (kare 10) | 68 |
| dusman_kuzgun_saldiri | 18 | kesik kenar: 13 kare, en uzun 98 px (kare 10) | 23 |
| dusman_kuzgun_yuru | 24 | kesik kenar: 7 kare, en uzun 165 px (kare 14) | 9 |
| dusman_olu_buyucu_olum | 16 | tamam | 6 |
| dusman_olu_buyucu_saldiri | 18 | kesik kenar: 5 kare, en uzun 53 px (kare 9) | 1 |
| dusman_olu_buyucu_yuru | 17 | kesik kenar: 2 kare, en uzun 25 px (kare 4) | 5 |
| dusman_runlu_muhafiz_olum | 20 | tamam | 1 |
| dusman_runlu_muhafiz_saldiri | 18 | tamam | 1 |
| dusman_runlu_muhafiz_yuru | 24 | tamam | 12 |
| dusman_varhol_sovalyesi_olum | 20 | tamam | 15 |
| dusman_varhol_sovalyesi_saldiri | 18 | kesik kenar: 1 kare, en uzun 32 px (kare 2) | 2 |
| dusman_varhol_sovalyesi_yuru | 14 | tamam | 10 |
| kahraman_sarya_bekle | 24 | tamam | 0 |
| kahraman_sarya_kalk | 8 | tamam | 0 |
| kahraman_sarya_olum | 10 | tamam | 0 |
| kahraman_sarya_saldiri | 10 | tamam | 0 |
| kahraman_sarya_yetenek | 10 | tamam | 0 |
| kahraman_sarya_yuru | 10 | tamam | 0 |
| kahraman_sarya_yuru_arka | 10 | tamam | 0 |
| kahraman_thorgar_bekle | 24 | tamam | 0 |
| kahraman_thorgar_kalk | 8 | tamam | 0 |
| kahraman_thorgar_olum | 10 | tamam | 0 |
| kahraman_thorgar_saldiri | 10 | tamam | 1 |
| kahraman_thorgar_yetenek | 10 | tamam | 1 |
| kahraman_thorgar_yuru | 10 | tamam | 0 |
| kahraman_thorgar_yuru_arka | 10 | tamam | 0 |
| kahraman_velmora_bekle | 24 | tamam | 0 |
| kahraman_velmora_kalk | 8 | tamam | 1 |
| kahraman_velmora_olum | 10 | tamam | 1 |
| kahraman_velmora_saldiri | 10 | tamam | 0 |
| kahraman_velmora_yetenek | 10 | tamam | 1 |
| kahraman_velmora_yuru | 10 | tamam | 0 |
| kahraman_velmora_yuru_arka | 10 | tamam | 0 |
| asker_agir_piyade_bekle | 24 | tamam | 0 |
| asker_agir_piyade_olum | 9 | tamam | 1 |
| asker_agir_piyade_saldiri | 7 | tamam | 1 |
| asker_agir_piyade_yuru | 8 | tamam | 1 |
| asker_berserker_bekle | 24 | tamam | 0 |
| asker_berserker_olum | 9 | tamam | 1 |
| asker_berserker_saldiri | 8 | tamam | 1 |
| asker_berserker_yuru | 8 | tamam | 0 |
| asker_milis_bekle | 24 | tamam | 0 |
| asker_milis_olum | 9 | tamam | 1 |
| asker_milis_saldiri | 8 | tamam | 0 |
| asker_milis_yuru | 8 | tamam | 0 |
| dusman_ates_iblisi_yuru_arka | 8 | tamam | 0 |
| dusman_ates_iblisi_yuru_on | 8 | tamam | 0 |
| dusman_bataklik_balcigi_yuru_arka | 8 | tamam | 0 |
| dusman_bataklik_balcigi_yuru_on | 8 | tamam | 0 |
| dusman_buz_trolu_yuru_arka | 8 | tamam | 0 |
| dusman_buz_trolu_yuru_on | 8 | tamam | 0 |
| dusman_goblin_saman_yuru_arka | 8 | tamam | 0 |
| dusman_goblin_saman_yuru_on | 8 | tamam | 0 |
| dusman_goblin_yuru_arka | 8 | tamam | 0 |
| dusman_goblin_yuru_on | 8 | tamam | 0 |
| dusman_hayalet_yuru_arka | 8 | tamam | 14 |
| dusman_hayalet_yuru_on | 8 | tamam | 18 |
| dusman_haydut_kalkan_yuru_arka | 8 | tamam | 0 |
| dusman_haydut_kalkan_yuru_on | 8 | tamam | 0 |
| dusman_haydut_zirhli_yuru_arka | 8 | tamam | 0 |
| dusman_haydut_zirhli_yuru_on | 8 | tamam | 0 |
| dusman_iskelet_yuru_arka | 8 | tamam | 0 |
| dusman_iskelet_yuru_on | 8 | tamam | 0 |
| dusman_kemik_dev_yuru_arka | 8 | tamam | 0 |
| dusman_kemik_dev_yuru_on | 8 | tamam | 0 |
| dusman_kos_yuru_arka | 8 | tamam | 0 |
| dusman_kos_yuru_on | 8 | tamam | 0 |
| dusman_kurt_yuru_arka | 8 | tamam | 1 |
| dusman_kurt_yuru_on | 8 | tamam | 0 |
| dusman_olu_buyucu_yuru_arka | 8 | tamam | 0 |
| dusman_olu_buyucu_yuru_on | 8 | tamam | 0 |
| dusman_runlu_muhafiz_yuru_arka | 8 | tamam | 0 |
| dusman_runlu_muhafiz_yuru_on | 8 | tamam | 0 |
| dusman_varhol_sovalyesi_yuru_arka | 8 | tamam | 0 |
| dusman_varhol_sovalyesi_yuru_on | 8 | tamam | 0 |
| efx_kule_duman | 16 | tamam | 0 |
| dunya_kus_suru | 4 | tamam | 16 |
| kahraman_aldric_bekle | 24 | tamam | 0 |
| kahraman_aldric_kalk | 8 | kesik kenar: 1 kare, en uzun 33 px (kare 7) | 1 |
| kahraman_aldric_olum | 12 | tamam | 4 |
| kahraman_aldric_saldiri | 16 | tamam | 49 |
| kahraman_aldric_yetenek | 14 | tamam | 8 |
| kahraman_aldric_yuru_arka | 20 | tamam | 9 |
| asker_bekle | 30 | tamam | 0 |
| asker_yuru | 20 | tamam | 9 |
| asker_saldiri | 16 | tamam | 0 |
| asker_olum | 18 | tamam | 8 |
| sovalye_bekle | 30 | tamam | 0 |
| sovalye_yuru | 20 | tamam | 8 |
| sovalye_saldiri | 16 | tamam | 0 |
| sovalye_olum | 18 | tamam | 14 |
| kh_zafer_aldric | 24 | tamam | 0 |
| kh_zafer_sarya | 24 | tamam | 0 |
| kh_zafer_velmora | 24 | tamam | 0 |
| kh_zafer_thorgar | 24 | tamam | 0 |
| kahraman_aldric_yuru | 20 | tamam | 23 |
| kule_balista_1_bekle | 36 | tamam | 0 |
| kule_balista_1_saldiri_sag | 30 | tamam | 0 |
| kule_balista_1_saldiri_sol | 30 | tamam | 0 |
| kule_balista_2_bekle | 36 | tamam | 0 |
| kule_balista_2_saldiri_sol | 30 | tamam | 0 |
| kule_balista_3_bekle | 36 | tamam | 0 |
| kule_balista_3_saldiri_sag | 30 | tamam | 0 |
| kule_balista_3_saldiri_sol | 30 | tamam | 0 |
| kule_maden_1_bekle | 36 | tamam | 0 |
| kule_maden_2_bekle | 36 | tamam | 0 |
| kule_maden_3_bekle | 36 | tamam | 0 |
| kule_firtina_1_bekle | 36 | tamam | 0 |
| kule_firtina_1_saldiri | 30 | kesik kenar: 3 kare, en uzun 26 px (kare 14) | 1 |
| kule_firtina_2_bekle | 36 | tamam | 0 |
| kule_firtina_2_saldiri | 30 | tamam | 0 |
| kule_firtina_3_bekle | 36 | tamam | 0 |
| kule_firtina_3_saldiri | 30 | tamam | 0 |
| kule_kartal_1_bekle | 36 | tamam | 0 |
| kule_kartal_2_bekle | 36 | tamam | 0 |
| kule_kartal_3_bekle | 36 | kesik kenar: 1 kare, en uzun 48 px (kare 5) | 0 |
| kule_simyaci_1_bekle | 36 | tamam | 0 |
| kule_simyaci_1_saldiri | 30 | tamam | 1 |
| kule_simyaci_2_bekle | 36 | tamam | 0 |
| kule_simyaci_2_saldiri | 30 | tamam | 0 |
| kule_simyaci_3_bekle | 36 | tamam | 0 |
| kule_simyaci_3_saldiri | 30 | tamam | 5 |
| kule_run_1_bekle | 36 | tamam | 0 |
| kule_run_2_bekle | 36 | tamam | 1 |
| kule_run_3_bekle | 36 | tamam | 18 |
| kule_ayaz_dal_firtina_bekle | 36 | tamam | 24 |
| kule_ayaz_dal_firtina_saldiri | 30 | tamam | 24 |
| kule_balista_dal_kanca_bekle | 36 | tamam | 0 |
| kule_balista_dal_kanca_saldiri_sag | 30 | tamam | 15 |
| kule_balista_dal_kanca_saldiri_sol | 30 | tamam | 0 |
| kule_balista_dal_mizrak_bekle | 36 | tamam | 0 |
| kule_ejder_dal_mancinik_bekle | 36 | tamam | 0 |
| kule_ejder_dal_mancinik_saldiri | 30 | tamam | 15 |
| kule_ejder_dal_nefes_bekle | 36 | tamam | 2 |
| kule_firtina_dal_gokgurultusu_bekle | 36 | tamam | 11 |
| kule_firtina_dal_gokgurultusu_saldiri | 30 | kesik kenar: 30 kare, en uzun 97 px (kare 5) | 1 |
| kule_firtina_dal_zincir_bekle | 36 | tamam | 0 |
| kule_firtina_dal_zincir_saldiri | 30 | tamam | 6 |
| kule_gozcu_dal_keskin_bekle | 36 | tamam | 0 |
| kule_gozcu_dal_keskin_saldiri_sag | 30 | tamam | 0 |
| kule_gozcu_dal_keskin_saldiri_sol | 30 | tamam | 0 |
| kule_gozcu_dal_okyagmuru_bekle | 36 | tamam | 0 |
| kule_gozcu_dal_okyagmuru_saldiri_sag | 30 | tamam | 6 |
| kule_gozcu_dal_okyagmuru_saldiri_sol | 30 | tamam | 3 |
| kule_kartal_dal_grifon_bekle | 36 | tamam | 0 |
| kule_kartal_dal_suru_bekle | 36 | kesik kenar: 4 kare, en uzun 33 px (kare 25) | 5 |
| kule_kisla_dal_berserk_bekle | 36 | tamam | 0 |
| kule_kisla_dal_muhafiz_bekle | 36 | tamam | 0 |
| kule_kisla_dal_muhafiz_saldiri | 30 | tamam | 0 |
| kule_maden_dal_darphane_bekle | 36 | tamam | 0 |
| kule_maden_dal_muhafiz_bekle | 36 | tamam | 0 |
| kule_run_dal_savas_bekle | 36 | tamam | 19 |
| kule_simyaci_dal_asit_bekle | 36 | tamam | 0 |
| kule_simyaci_dal_asit_saldiri | 30 | tamam | 5 |
| kule_simyaci_dal_veba_bekle | 36 | tamam | 0 |
| kule_simyaci_dal_veba_saldiri | 30 | tamam | 4 |
| kule_balista_dal_mizrak_saldiri_sol | 30 | tamam | 0 |
| kule_fuzyon_asit_1_saldiri | 18 | tamam | 8 |
| kule_fuzyon_buhar_1_saldiri | 18 | tamam | 4 |
| kule_fuzyon_buhar_2_saldiri | 18 | tamam | 0 |
| kule_kartal_dal_suru_saldiri | 18 | tamam | 0 |
| kule_maden_1_saldiri | 18 | tamam | 0 |
| kule_maden_2_saldiri | 18 | tamam | 3 |
| kule_maden_3_saldiri | 18 | tamam | 0 |
| kule_maden_dal_darphane_saldiri | 18 | tamam | 0 |
| kule_maden_dal_muhafiz_saldiri | 18 | tamam | 6 |
| kule_run_1_saldiri | 18 | tamam | 19 |
| kule_run_2_saldiri | 18 | tamam | 16 |
| kule_run_3_saldiri | 18 | tamam | 16 |
| kule_run_dal_sarsinti_saldiri | 18 | tamam | 16 |
| kule_run_dal_savas_saldiri | 18 | tamam | 16 |
| kule_ayaz_2_saldiri | 30 | tamam | 13 |
| kule_ayaz_dal_muhur_bekle | 36 | tamam | 0 |
| kule_ayaz_dal_muhur_saldiri | 30 | tamam | 14 |
| kule_balista_2_saldiri_sag | 30 | tamam | 0 |
| kule_balista_dal_mizrak_saldiri_sag | 30 | tamam | 0 |
| kule_ejder_dal_nefes_saldiri | 30 | tamam | 0 |
| kule_fuzyon_asit_2_saldiri | 30 | tamam | 0 |
| kule_fuzyon_curuk_1_saldiri | 30 | tamam | 0 |
| kule_fuzyon_curuk_2_saldiri | 30 | tamam | 0 |
| kule_fuzyon_duman_1_saldiri | 30 | tamam | 0 |
| kule_fuzyon_duman_2_saldiri | 30 | tamam | 0 |
| kule_fuzyon_kutup_1_saldiri | 30 | tamam | 14 |
| kule_fuzyon_kutup_2_saldiri | 30 | tamam | 14 |
| kule_fuzyon_simsek_1_saldiri | 30 | tamam | 0 |
| kule_fuzyon_simsek_2_saldiri | 30 | tamam | 0 |
| kule_run_dal_sarsinti_bekle | 36 | tamam | 0 |
| kule_kartal_1_bos | 1 | tamam | 0 |
| kule_kartal_2_bos | 1 | tamam | 0 |
| kule_kartal_3_bos | 1 | tamam | 0 |
| kule_kartal_dal_grifon_bos | 1 | tamam | 0 |
| kule_kartal_1_saldiri_sag | 30 | tamam | 0 |
| kule_kartal_1_saldiri_sol | 30 | tamam | 0 |
| kule_kartal_2_saldiri_sag | 30 | tamam | 0 |
| kule_kartal_2_saldiri_sol | 30 | tamam | 0 |
| kule_kartal_3_saldiri_sag | 30 | tamam | 0 |
| kule_kartal_3_saldiri_sol | 30 | tamam | 0 |
| kule_kartal_dal_grifon_saldiri_sag | 30 | tamam | 0 |
| kule_kartal_dal_grifon_saldiri_sol | 30 | tamam | 0 |
| kule_fuzyon_asit_1_bekle | 36 | tamam | 0 |
| kule_fuzyon_asit_2_bekle | 36 | tamam | 0 |
| kule_fuzyon_buhar_1_bekle | 36 | tamam | 0 |
| kule_fuzyon_buhar_2_bekle | 36 | tamam | 0 |
| kule_fuzyon_curuk_1_bekle | 36 | tamam | 0 |
| kule_fuzyon_curuk_2_bekle | 36 | tamam | 0 |
| kule_fuzyon_duman_1_bekle | 36 | tamam | 0 |
| kule_fuzyon_duman_2_bekle | 36 | tamam | 0 |
| kule_fuzyon_kutup_1_bekle | 36 | tamam | 0 |
| kule_fuzyon_kutup_2_bekle | 36 | tamam | 0 |
| kule_fuzyon_simsek_1_bekle | 36 | tamam | 0 |
| kule_fuzyon_simsek_2_bekle | 36 | tamam | 0 |
| kule_kisla_dal_berserk_saldiri | 30 | tamam | 0 |
| kule_ayaz_1_bekle | 36 | tamam | 31 |
| kule_ayaz_2_bekle | 36 | tamam | 2 |
| kule_ayaz_3_bekle | 36 | tamam | 1 |
| kule_ayaz_1_saldiri | 30 | tamam | 60 |
| kule_ayaz_3_saldiri | 30 | tamam | 0 |
| kule_ejder_1_bekle | 36 | tamam | 0 |
| kule_ejder_1_saldiri | 30 | tamam | 0 |
| kule_ejder_2_bekle | 36 | tamam | 0 |
| kule_ejder_2_saldiri | 30 | tamam | 1 |
| kule_ejder_3_bekle | 36 | tamam | 5 |
| kule_ejder_3_saldiri | 30 | tamam | 16 |
| kule_gozcu_1_bekle | 36 | tamam | 0 |
| kule_gozcu_1_saldiri_sag | 30 | tamam | 0 |
| kule_gozcu_1_saldiri_sol | 30 | tamam | 0 |
| kule_gozcu_2_bekle | 36 | tamam | 0 |
| kule_gozcu_2_saldiri_sag | 30 | tamam | 0 |
| kule_gozcu_2_saldiri_sol | 30 | tamam | 0 |
| kule_gozcu_3_bekle | 36 | tamam | 0 |
| kule_gozcu_3_saldiri_sag | 30 | tamam | 0 |
| kule_gozcu_3_saldiri_sol | 30 | tamam | 6 |
| kule_kisla_1_bekle | 36 | tamam | 0 |
| kule_kisla_1_saldiri | 30 | tamam | 0 |
| kule_kisla_2_bekle | 36 | tamam | 0 |
| kule_kisla_2_saldiri | 30 | tamam | 0 |
| kule_kisla_3_bekle | 36 | tamam | 0 |
| kule_kisla_3_saldiri | 30 | tamam | 0 |
