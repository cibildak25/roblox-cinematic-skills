---
name: rng-reveal-sfx
description: Sound design for rare-roll reveals in Roblox RNG and gacha-style games, with measured target numbers - the bass bed, the climb, the break, the hole, the boom, the tail - and a recipe per layer. Use when making, choosing, timing or mixing the sound of a reveal, impact, climb or aura loop.
---

# Reveal sound

Four stretches of a public compilation of Sol's RNG cutscenes (odds from 1 in 190K to 1 in 900M) were measured in December 2026: level, spectral centre and energy per band. The video is compressed and has music in it, so treat levels as relative. **An agent cannot hear:** these are numbers, a person's ears decide.

| Phase | Level (dBFS RMS, 40 ms) | Where the energy is |
|---|---|---|
| Core turning | -20 to -14, steady | 60-95% below 120 Hz. Almost nothing above 4 kHz |
| Climb, last 1.5-2 s | rises 5-7 dB | sub grows again, mids appear |
| Hits inside the climb | three peaks near -11, 1.0-1.1 s apart, 5 dB over the bed | low plus low-mid |
| Break: cracks | -17 to -20 in bursts, gaps down to -27 | flips: 60-90% ABOVE 4 kHz, one burst every 0.35-0.6 s |
| Aura appears | the loudest moment, -12 to -13 | everything at once, 100 Hz to 4 kHz and up |
| Tail | falls 8-10 dB in 2-2.5 s | darkens as it falls |

## Rules
1. **The bed is felt, not heard.** Deep drone, no melody, from the first frame.
2. **Dark while waiting, bright at the break.** The flip from sub to glass is the thrill. Do not spend highs early.
3. **Leave a hole.** 0.2-0.8 s near silence before the boom. Duck everything, music too.
4. **One boom,** exactly on the frame the aura is visible, 5 dB or more over all before it.
5. **Hits speed the heart:** three pulses in the climb, each a little brighter.
6. **The break has its own material:** glass, stone, metal, ice, paper. It names the item.
7. **Long tail.** The room rings 2-3 s while the title stands.
8. Rarer = lower bed, longer hole, more layers at the boom, longer tail. Not simply louder.

## Layers

| Layer | Recipe | Peak against the boom |
|---|---|---|
| Bed | two sines 38-55 Hz slightly detuned, swell 0.3-0.5 Hz, brown noise under 120 Hz | -8 dB |
| Air | pink noise band 300-900 Hz, moves left to right | -16 dB |
| Pulse | sine drop 90 to 45 Hz, 180 ms, soft click on top | -5 dB, +1 dB each |
| Climb | noise band opening 200 Hz to 2 kHz over 1.5-2 s, ends dead | -6 dB at its end |
| Break | 3-5 short bursts of the material, 4-10 kHz, uneven gaps 0.3-0.6 s | -5 dB |
| Boom | sub drop 70 to 32 Hz over 0.9 s + thump 120-250 Hz + short bright crack | 0 |
| Tail | dark reverb of the boom, 2.5 s, plus a thin shimmer 5-8 kHz at -20 dB | falls |
| Aura loop | seamless 6-10 s, the item's material, never a heartbeat | below -24 dB |

The recipes are design targets derived from the table above, not measurements of single layers.

## In Roblox
- One clock with the picture. Play from the scene's time, not from tweens. Preload first.
- Phones have no sub: every bed and boom also needs energy at 120-250 Hz.
- Duck music to nothing in the hole, back over 1.5 s after the tail. Skip stops every long sound.
- Reveals of other players: only the boom, quiet and in 3D.
- Use your own renders or licensed audio. Never take audio from a video.

## Check
- [ ] Over half of the energy under 120 Hz while waiting?
- [ ] A hole of at least 0.2 s?
- [ ] Boom 5 dB over the climb, on the exact frame?
- [ ] Does it work through a phone speaker?
- [ ] Did a person listen?
