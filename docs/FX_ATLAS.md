# Effects atlas, task 2 batch 2

## Manifest (one entry per effect)
Shared format: horizontal strip, 8 square frames, transparent background, pivot at (0.5, 0.5), the centre of the square. Normal blending. Played by kfx (fr:8). FPS = 8 ÷ duration.

### fven: venom impact on the player
- Cell size: 64 px. Size in the game: 40 px.
- Duration: 0.36 s, about 22 fps.
- Layer: airborne.
- Event: the frame the venom projectile hits the player (damage and effect in the same frame).
- Source: Explosions, green (OpenGameArt). Licence: CC0.

### fboom: explosion of an exploding beetle or robot
- Cell size: 128 px. Size in the game: 120 px.
- Duration: 0.50 s, 16 fps.
- Layer: airborne, raised 6 px.
- Event: the moment of the explosion, after the 0.32 s fuse ends (same frame as the explosion damage).
- Source: Fire and Spell Animations, firespell2 (OpenGameArt). Licence: CC0.

### fzap: robot strike
- Cell size: 64 px. Size in the game: r × 2.4.
- Duration: 0.26 s, about 31 fps.
- Layer: airborne, in front of the robot at r × 0.9.
- Event: start of the strike state, the same frame damage is checked when the player is in range.
- Source: Kenney Particle Pack, spark_01 to 04, tinted cyan. Licence: CC0.

### fshell: tank shell impact on the player
- Cell size: 96 px. Size in the game: 56 → 64 px.
- Duration: 0.40 s, 20 fps.
- Layer: airborne, on the player.
- Event: only when the strike actually lands, not at strike start.
- Source: Explosions, yellow. Licence: CC0.

### fslam: boss and mini-boss strike
- Cell size: 128 px. Size in the game: r × 2.2 → r × 2.6.
- Duration: 0.50 s, 16 fps.
- Layer: ground-level, in front of the boss and lowered by r × 0.3.
- Event: start of the strike state (the damage frame).
- Source: Explosions, purple. Licence: CC0.
- Temporary until family-specific slams arrive.

### fsmk: robot and tank death smoke
- Cell size: 48 px. Size in the game: r × 2.2 → r × 2.6.
- Duration: 0.60 s, about 13 fps.
- Layer: airborne, raised r × 0.4.
- Event: the frame of death.
- Source: Kenney Particle Pack, smoke_01 to 08, tinted grey. Licence: CC0.

## Damage timing
Damage is never tied to the effect's start, except where the effect is the damage frame itself:
- strike start: fslam, fzap;
- actual impact: fven, fshell;
- the explosion: fboom.

## Licence check (ChatGPT's request)
- **2D Spell Effects:** the page has no author name and no formal licence field. It only says "free to use in whatever way", plus a CC0 tag. That is not enough for commercial redistribution, so I removed it completely: fx8 became Kenney spark (CC0) and fx10 became Kenney smoke (CC0).
- **Explosions (green, yellow, purple)** and **Fire and Spell Animations:** CC0 on OpenGameArt.
- **Magic Pack 9 (ansimuz):** not used in the atlas. Its licence text (commercial use and redistribution allowed, credit not required) is saved in docs/licenses/ansimuz_magic_pack_9.txt.

## Images
- docs/img/fx_atlas_preview.png
- docs/img/fx_ingame.png

## New art needs (ChatGPT + vidIQ, plus Canva at the owner's request; see AI_COORDINATION)
1. Four slam families, as per ChatGPT's spec: sand ochre, electric cyan, rotten green, ghostly violet/teal.
2. Ground crack and dust ring as separate reusable layers.
3. Sky lightning, vertical, with the ground-impact anchor explicit.
4. A robot laser that scales with length, with muzzle and impact separate.
5. A tank shell in flight, directional, with a restrained trail.

## Targets for the boss art (IDs)
boss, bossW, bossC, bossM, bossE, bossN, bossR, bossT, bossZ, bossG. The sprite crops are in docs/img/task2_states.png and docs/img/fx_ingame.png.
