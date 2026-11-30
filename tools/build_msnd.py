import subprocess,os,json,base64,sys
B='ASSETS_DIR/'
C1=B+'x_creature1/';C2=B+'x_creature2/';Z=B+'x_zombies/zombies/';M=B+'x_combat150/'
SP=M+'04_magic_spells/';RG=M+'02_combat_ranged/';EX=M+'03_explosions_destruction/';ML=M+'01_combat_melee/'
# fam -> kind -> [(file, maxdur)]
S={
 'scorp':{'w':[C1+'bug_01.ogg',C2+'bug_05.ogg'],'h':[C1+'bug_03.ogg',C2+'bug_08.ogg'],'d':[C2+'bug_09.ogg',C1+'bug_04.ogg']},
 'bug':{'w':[C2+'bug_06.ogg',C2+'bug_07.ogg'],'h':[C2+'bug_10.ogg'],'d':[C1+'bug_02.ogg']},
 'cobra':{'w':[C1+'breath.ogg'],'h':[C1+'hurt_03.ogg'],'d':[ML+'SmallImpact_02_s01.wav']},
 'lizard':{'w':[C2+'attack_03.ogg'],'h':[C1+'hurt_01.ogg'],'d':[ML+'SmallImpact_01_s01.wav',ML+'SmallImpact_03_s01.wav']},
 'zomb':{'w':[Z+'zombie-3.wav',Z+'zombie-5.wav',Z+'zombie-11.wav'],'h':[Z+'zombie-24.wav',Z+'zombie-13.wav'],'d':[Z+'zombie-8.wav',Z+'zombie-12.wav']},
 'armor':{'w':[C2+'stomp_01.ogg'],'s':[ML+'impact_punch_heavy_000_48kHz_16bit_0.65s_8fb58ba7_s02.wav'],'h':[C2+'grunt_06.ogg'],'d':[ML+'impact_punch_heavy_002_48kHz_16bit_0.46s_565485a1_s02.wav']},
 'robot':{'w':[SP+'Retro Charge 07_s05.wav'],'s':[SP+'EnergyZap_s01.wav'],'h':[SP+'Retro Electric Short 03_s05.wav'],'d':[EX+'ElectricExplosion_s01.wav']},
 'tank':{'w':[SP+'Retro Charge 13_s05.wav'],'s':[RG+'HeavyShot_01_s01.wav',RG+'HeavyShot_02_s01.wav'],'d':[EX+'explosion_crunch_000_48kHz_16bit_0.78s_e875be4e_s04.wav']},
 'ghost':{'w':[C2+'weird_06.ogg',C1+'weird_01.ogg'],'h':[C1+'weird_03.ogg'],'d':[C2+'alien_07.ogg']},
 'dust':{'w':[SP+'Wind Spell Impact 1_s07.wav'],'d':[SP+'Wind Spell Impact 2_s07.wav']},
 'hawk':{'w':[C1+'scream_01.ogg'],'d':[C1+'scream_02.ogg']},
 'big':{'w':[C2+'roar_04.ogg',C2+'roar_05.ogg'],'h':[C2+'monster_08.ogg'],'d':[ML+'impact_punch_heavy_004_48kHz_16bit_0.54s_b437d453_s02.wav']},
}
MAXD={'w':.75,'s':.6,'h':.45,'d':.8}
out={};tot=0;os.makedirs('/home/claude/msnd/mp3',exist_ok=True)
for fam,K in S.items():
  for k,fl in K.items():
    for i,f in enumerate(fl):
      md=MAXD[k]*(1.6 if fam=='big' else 1)
      key=f'm_{fam}_{k}{i}';o=f'/home/claude/msnd/mp3/{key}.mp3'
      af=f"silenceremove=start_periods=1:start_threshold=-45dB,atrim=0:{md},afade=t=out:st={md*0.7:.3f}:d={md*0.3:.3f},loudnorm=I=-16:TP=-2:LRA=11"
      subprocess.run(['ffmpeg','-v','error','-y','-i',f,'-af',af,'-ac','1','-ar','22050','-b:a','40k',o],check=True)
      b=open(o,'rb').read();tot+=len(b);out[key]='data:audio/mpeg;base64,'+base64.b64encode(b).decode()
json.dump(out,open('/home/claude/msnd/msnd.json','w'))
print(len(out),'clips',tot,'bytes', sum(len(v) for v in out.values()),'b64')
