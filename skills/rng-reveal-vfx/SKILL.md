---
name: rng-reveal-vfx
description: Stage rare rolls and auras in a Roblox RNG game so the rarity is felt before the number is read. Beat structure, how the stage grows with the odds, aura anatomy and size, and a checklist, taken from a frame-by-frame study of a top RNG game. Use when designing roll openings, reveal cutscenes, rarity tiers, auras or impact frames.
---

# Reveals and auras for RNG games

Source: stills of a public 43-minute compilation of the cutscenes in Sol's RNG, sorted by odds, studied in December 2026. This is analysis of pacing and structure. **Learn the grammar, not the pictures:** no names, symbols, characters or shapes from it. Not affiliated with that game.

Sound for the same beats: skill `rng-reveal-sfx`. Building it well: skill `roblox-cinematic-craft`.

## The grammar

| Beat | Time | On screen |
|---|---|---|
| 1 Hook | 0-0.3 s | The world is gone at once. A full-screen stage takes over, no slow fade |
| 2 One core | 1-5 s | ONE bright shape, dead centre, 10-25% of screen height. Swells unevenly, about two swings a second. The rest is dark |
| 3 Room | same time | The backdrop says the rarity: black, then gradient, then moving weather, then a place |
| 4 Growth | last 1-2 s | Core grows 1.5-2.5x, rays get longer, backdrop lifts |
| 5 Break | 0.3-3 s | One hard cut: white-out, cracks in 3-4 jumps, black silence, a line of text, a pair of eyes |
| 6 Aura | 0.5-1 s | The player stands there wearing it already. No walk-in, no assembly |

Why it works: one focus, a dark frame, a clear climb, one break, instant payoff.

## Rarity is in the room, then in the story

| Odds in the study | Stage | Length seen |
|---|---|---|
| 1K-10K | flat black or vignette, small core or none | 1-2 s |
| 10K-100K | black, coloured 4-ray core | 3-4 s |
| 100K-1M | same core, then white-out and cracks | about 9 s |
| 1M-10M | charcoal gradient, more rays, first dust | 4-6 s |
| 10M-100M | gradient in the aura's colour, drifting specks, horizon bands | about 9.5 s |
| 100M-1B | its own room: rings, clouds, silhouettes. Breaks become personal | 8-12 s |
| 1B+ | a short film: creatures, text, several places, silence | 15-30 s |

Scale the ladder to your own odds. Example for a game that goes from 1 in 298 to 1 in 5,000,000: common half = a pop on the player under 1 s; next = black stage and core, 2-3 s; next = core and break, 4-5 s; top 150 = coloured room, 5-6 s; top 75 = own room, 7-9 s; top 10 = a 3D place with a camera, 9-13 s; number 1 = a short film.

The core is never a plain star. It is the item's own motif.

## Building a room
- 5-7 depth layers: far glow, slow cloud, mid silhouettes, rings round the core, core, near blurred pieces that cross the lens, grain.
- Rings are torn, uneven brush arcs at different speeds. Never a clean circle.
- One hue plus white. A second hue only at the edge or at the break.
- Something passes in front of the core at least once.

## The break: one per item, never the same twice in a row
Cracks in jumps; total black and silence; the core swallows its own light, then bursts; the frame splits; a cut to a completely different bright place; a line of text; the camera falls through the core.

## Anatomy of a rare aura
1. **Size:** 3-5x the player's height, wide and tall. The player is the small dark thing in the middle.
2. **Three floors:** GROUND pool (swirling disc 2-3x wider than the player), BODY column (wisps, flames, shards), CROWN (one huge emblem over or behind the head).
3. **The crown is the identity.** You know the aura from its crown alone.
4. **Contrast pair:** hot core against a cold edge, or black against white. One colour reads flat.
5. **Torn edges:** flame, smoke, shards. No clean outline.
6. It lights the floor softly and wide. No hard spotlight circle.

Size guide (total height in studs): 6 for the most common, 12 around rank 400, 18 at 150, 26 at 75, 34 at 10, 40 at 1. Keep face and torso clear.

## Do better than the reference
- No held full white. Use a soft one that decays, and none in reduced-flash mode. Never more than 3 flashes a second.
- Always skippable.
- Go 3D for the rare tiers. The reference is mostly a flat screen picture.
- Show real odds. The server decides the roll; the client only plays it.

## Check
- [ ] Squint: one focus, dark frame round it?
- [ ] Does the room say the odds without the number?
- [ ] One break nobody expects?
- [ ] Aura at 60 studs: is the crown recognisable?
