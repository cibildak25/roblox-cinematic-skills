# Song and sound

An agent cannot hear. It can measure. Say so, and let a person judge the balance.

## Song
- Only audio you may use: the official upload on the Creator Store, a licensed library, or your own. Never rip it from a video.
- **Measure it.** In a playtest play the loud part, read `PlaybackLoudness` every frame, keep the highest of every 50 ms. The quietest bin just before the loudest one is the silence, the loudest is the drop, the distance between peaks is the beat.
- Build the film backwards from the drop. Cuts and hits sit on multiples of the beat.
- No rights yet? Then no substitute song. Let silence do the work: one long bed, it dies 0.3 s before the turn, 1.5 to 2 s of nearly nothing with one small sound, then three layers at once (crack, body, deep).

## Starting a sound on the right frame
Files have silence before their loud moment. One bell was silent until 3.0 s and was started at 1.3 s: measured loudness 8 instead of 170, on every hit. The cue table looked right; only measuring the finished film showed it.
- `../scripts/sound_peaks.luau` lists where each sound starts and peaks.
- Start **inside** the file so the peak lands on the frame. Note every file's peak time next to its id.
- A cue in the table is no proof that it is heard. Measure the finished film.

## Cue sheet of a climb and burst
| When | Sound |
|---|---|
| hard cut | dry click + deep drone loop |
| every count | pulse, two voices in turn, pitch and volume up a little each time |
| before the hole | reversed swell whose own peak is exactly at the hole |
| hole | everything stops |
| first light | one glass ring |
| burst | boom + body + sub together, shimmer on top |
| after | long reverb tail, about 4 s |

## Rules
- One SoundGroup per film under the player's SFX group, so the settings slider counts.
- Stop all long sounds on skip, death and error. Preload with the pictures.
- Every scene has one **material** voice: glass, water, metal, paper.
- Never the built-in sounds everybody knows (`swordslash`, `unsheath`, `button.wav`). Players hear it at once.
- Buttons: peak within 0.05 s, over in 0.3 s.
- Whoosh: start 0.07 to 0.09 s after the motion begins. Air is loudest when the blade is fastest.
- Phones have no sub. Every boom also needs energy between 120 and 2500 Hz.
- Comic sounds (boing, slide, twang) stay under 15% of the level, if at all. A pitch slide one can hear as a tune is goofy.
- Low pitch (0.45 to 0.7) turns a gong, a groan or a music box into something wrong. Good for horror.
