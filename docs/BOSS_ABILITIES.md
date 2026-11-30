# Boss abilities (owner-approved; branch boss-abilities)
Damage values come from the boss's own dmg or the existing projectile formula. No basic stats changed. Every ability has a windup and a sound, and none of them runs during another state.

## bossR (robot)
- **Laser** (any HP):
  - when the player is 140 to 420 px away, every 7 s;
  - aims and locks the direction, then a 0.65 s windup (charging frames);
  - then a beam lasting 0.35 s, 540 px long and 18 px half-width;
  - one hit per shot: dmg × 0.8.
  - The beam scales in length only, with the muzzle and impact drawn separately.
- **Flight** (at 50% HP or less):
  - lasts 8 s, with a 30 s cooldown;
  - takeoff frames, hover, then landing;
  - every 1.2 s, a 3-shot spread aimed at the player (6 + 1.2 × wave, the same as venom);
  - while airborne it is immune to melee and shield contact, but projectiles and lightning hit it;
  - no collision while airborne;
  - a message tells the player to use ranged weapons;
  - no softlock: the flight is timed and always ends.

## bossT (tank)
- **Artillery** (at 35% HP or less), every 6 s:
  - a 0.8 s firing animation;
  - 3 warning circles (radius 46): one on the player and two nearby;
  - impact after 1.2 s, with the shell effect;
  - damage dmg × 0.7, only if the player is inside a circle;
  - one hit at most per volley.

## bossZ (zombie)
- **Summon** every 12 s:
  - a 1 s animation;
  - 2 normal zombies, independent entities, up to 6 alive at once.

## bossG (ghost)
- **Cast** every 7 s within 460 px:
  - 0.8 s, then 5 orbs in a spread (the venom projectile formula).

## Tests
- Robot (20 s): the laser fired; flight lasted 8 s with up to 9 projectiles.
- Tank: 3 circles at a time.
- Zombie (60 s): never more than 6 summoned.
- Ghost: 5 orbs.
- 20 maps plus survival run with no errors.
- Picture: docs/img/boss_abilities.png
