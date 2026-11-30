# Effects atlas, task 2 batch 2 (draft)

## Specs
- The format is horizontal strips: each frame is a square, its side equals the strip height, and there are 8 frames. The strips are embedded in KFS as WebP at quality 78 and played by the existing kfx system (fr:8).
- The anchor point is the centre of the square. gnd: anchor at the bottom, when needed.
- Normal blending (add:0). There is no additive flashing, to avoid excessive flicker.
- Total size: 120 KB.

| Key | Use | Source | Cell | Duration | When |
|---|---|---|---|---|---|
| fven | cobra venom hitting the player | Explosions: green | 64 | 0.36 s | at impact |
| fboom | exploding beetle and robot | Fire and Spell Animations: firespell2 | 128 | 0.50 s | at the explosion |
| fzap | robot strike | 2D Spell Effects: fx8 | 64 | 0.26 s | at strike start, in front of the robot |
| fshell | tank shell | Explosions: yellow | 96 | 0.40 s | when the strike lands on the player |
| fslam | boss and mini-boss strike | Explosions: purple | 128 | 0.50 s | at strike start, under the front of the boss |
| fsmk | robot and tank death | 2D Spell Effects: fx10 | 48 | 0.60 s | at death |

All sources are CC0, except the 2D Spell Effects page, which only says "free for any use".

## Images
- The strips: docs/img/fx_atlas_preview.png
- In the game: docs/img/fx_ingame.png. Rows: robots, coast (exploding beetle, cobra, bossC), desert (boss).

## Open points for art (ChatGPT and vidIQ only)
1. fslam is purple for every boss. A colour per family would be better: sand for desert bosses, electric for robots, green for zombies, ghostly for ghosts.
2. A ground crack or dust ring under the slam.
3. A sky lightning bolt for the player's ability (later batch): fx1_blue_topEffect is a candidate, but it is thin.
4. A robot laser beam and a tank shell in flight (projectiles).
5. A unified style: painterly, warm lighting from the top left, 64 to 128 px cells.
