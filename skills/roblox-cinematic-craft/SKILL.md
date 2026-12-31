---
name: roblox-cinematic-craft
description: Plan, build and check in-engine Roblox cutscenes ("films") and large worn auras so they look filmed instead of generated. Covers story in one sentence, beats timed to sound, camera, colour, bodies with weight, water, glass, sky, ground, titles, and a test routine that finds bugs before the player does. Use when making or fixing a roll reveal, boss intro, ultimate, cutscene or big aura in Roblox, or when one looks flat, cheap, empty, jittery or "made by AI".
---

# Roblox cinematic craft

Rules learned by building seven openings and auras for one Roblox game. Many were rejected, some of them several times. Most rules here exist because something failed first.

Read what the job needs:

| File | When |
|---|---|
| `references/look.md` | before the first picture: contrast, colour, surface, composition |
| `references/vfx.md` | drawing things: layers, beams, water, glass, sky, ground, explosions |
| `references/motion.md` | anything with a body, a weapon or a rider |
| `references/sound.md` | song sync, cue sheets, silence |
| `references/traps.md` | engine behaviour that costs hours |

## Way of working

1. **One scene at a time.** Finish it, show it, get a yes, then start the next. Three at once gave three weak ones.
2. **Look at the source first.** If the scene stands for something (a level, a boss, a song), watch it from start to end. Write down the one thing everybody knows it for, its colours, and the shape of its lettering. Ideas come from there, not from a genre.
3. **One sentence of story.** If the film does not fit in one sentence, cut shots.
4. **A beat table before any code:** time, shot, what is heard, what the body does.
5. **Hero object first,** then the acting, then the camera, then sound, then the aura.
6. **Everything is a function of time.** `scene:at(t, dt)`, no tweens. Any frame can then be drawn, skipped, slowed or tested.
7. **Watch the whole film as a dense contact sheet** (`scripts/sheet.py`, a picture every 0.4 s, looked at large). Five good stills once hid 59 broken frames.
8. Say plainly what was not tested.

## Rules for the film

- **Length:** 10 to 12 s. Longer only if every second brings something new. The same scene was "very long" at 17.6 s and right at 10.7 s.
- **Order that works:** calm place, threat grows to fill the sky (2 s), black blink, silence and slow motion (1.3 s), hit, fastest part, slow motion with the name, last hit, out.
- **One deed, full weight** beats six actions. Show effort by failing first: pull one, nothing; pull two, it gives a little and the foot slips; quiet; then the lift and everything at once. Every small gain is paid at once with a jolt, a splinter, a wider crack.
- **Camera:** one lens per shot (54 to 74 degrees), no zoom inside a shot, no shake except a tiny kick where something really lands. It is carried beside the actor and follows a little late.
- **Decide who the hero is.** This sets the framing:
  - *Object:* 40% of the picture height, player small, low and to the side.
  - *Player:* 20 to 40% of the height, face to the camera.
  - *World:* stay behind the player. They look at it, we look with them. No cut to the face.
- **At the biggest moment the eye draws back.** A long thing that goes up needs distance.
- **Title:** its own lettering, in the scene's colours, readable for 2.5 s. Over a moving hero, place it in camera space. Nothing bright may shine behind it. Check that every letter stays on screen on phones too.
- **End:** fade to black, put everything back behind the black, wait 0.45 s, open.
- **Never:** letterbox bars over the picture, full-screen white flashes, blur held longer than a cut, more than three changes of light a second. Skip always works.

## Rules for the worn aura

- One huge hero object that lights the ground and the wearer. No crowd of small coloured things, no flat ring, no plain plastic ball.
- **Every thing is a mesh, cards are only for light and sparks.** An aura made of cards that turn to the eye reads as flat.
- It is a place, not a decoration. Walking, turning, jumping and standing each get an answer.
- What stands round the wearer keeps **one size**. Lights that grow in a jump look like a bug. Answer with dust, a wave on the ground or brightness.
- Name and odds always face the viewer, inside the normal view.
- In first person, hide whatever is within 2.5 to 5 studs of the head.
- Everybody sees it: the server sets an id, every client draws it. Offer "smaller auras for others".
- Few and big beats many and small. "Make it bigger" does not mean "make more of it".

## Check before showing

Film
- [ ] Contact sheet from the first to the last picture. The first two seconds twice.
- [ ] A numeric check that steps the film without playing it: is actor or camera inside something, is anything between them, is the actor in the picture, how large. Explain every warning. The one that got waved away was a real bug.
- [ ] A smoothness check: second difference of position per frame. Shiver under 0.06 studs, no jumps except at real hits.
- [ ] Silence and hit sit on the measured sound.
- [ ] Skip, end and death all restore HipHeight, WalkSpeed, Anchored, camera and Lighting.
- [ ] Played once the way a player sees it, with every menu on.

Aura
- [ ] From behind, front, both sides, above, straight up, from the ground, first person, and at 6, 20, 40 and 90 studs.
- [ ] Moved like a player: stand, zigzag, strafe, run in a curve, spam jump, tap keys. A picture every 0.35 to 0.5 s.
- [ ] List every bug first, fix, then run the **same** hunt again.
- [ ] Put on and off six times: it is tiny while it grows, and rules for the grown one can break it.
- [ ] Seen by a second player. Frame rate noted.

A test that does not find the known bug proves nothing: run it on the old code too.

## Feedback, and what it really meant

| What was said | Cause | Rule |
|---|---|---|
| "nothing to say wow" | many small bright things, everything floating, no contact | one hero, one light, one ground |
| "looks like Lego" | a stiff mesh with a sliding texture | the shape itself must change |
| "camera is amateur" | zooms, shake, flashes | one lens, carried camera |
| "looks AI-made" (body) | one number drove the whole body | whole poses: eyes first, hands last |
| "looks AI-made" (text) | glow, gradient, rims, rolling digits all at once | special through form: one colour, one idea |
| "too much" | exaggeration | find the middle. Do not run back to the old version |
| "everything round it is empty" | only the hero was built | near, middle and far things in every picture |
| "the effect does nothing" | the camera flew through it at full speed | slow the world for 0.35 s and cut to the front |
| "change the animation" | a good body in a poor idea | change the idea, not the joints |
| same body move fails twice | blocky rigs cannot carry it | leave the body out of that shot |
