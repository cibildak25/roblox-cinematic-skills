# Drawing it in Roblox

Numbers are starting points that worked in one game. R = radius of the hero object in studs.

## Layers of a hero object, far to near
1. Dark copy behind everything (`LightEmission` 0, 8.4 R wide), so light has something to stand on under any sky.
2. Coloured veil (additive, 9.5 R, 30%).
3. Two corona pictures at two depths, turning against each other by 0.1 rad. Threads slide, nothing pulses.
4. Torn arcs, 5 R, two directions, two colours.
5. The solid mesh with SurfaceAppearance: colour, normal, roughness and an emissive mask.
6. A thin bright rim at the exact edge, a soft halo over the face, one lens bead, rare.
7. Threads and shafts from the edge, each with its own angle, length and pace.
8. A broken ring of about 30 rocks, sizes by a power law, thick in places and empty in others.
9. Ground: dark pool, two swirl pictures at two speeds, plates that rise when the wearer stands still.
10. Motes in two accent colours at every depth.

Fewer than about eight of these reads as amateur.

## Basics
- **Picture in space = one Beam:** `FaceCamera = false`, one segment, attachments turned by hand. Exact size, no wobble, scrolls with `TextureSpeed`.
- **Rope of light = Beam** with `FaceCamera = true`, 10+ segments, `CurveSize` for the bend, soft transparency at both ends. With one segment and soft ends it is invisible.
- `LightEmission` 1 is light, 0 is dark matter. Mix both: additive only looks like cheap glow.
- Brightness of layers adds up. Three rings and two walls at 1.2 each are white; 0.72, 0.46, 0.34 and 0.45 worked. Judge with everything on.
- Emissive strength: 0.5 resting, 2.6 to 4.4 worn, up to 7 on the burst.
- Move in many paces at once, 0.02 to 0.9 rad/s. Nothing shares a beat except the counts.
- A Trail or Beam without a texture is a flat patch. Always a texture.
- Any floor picture must fade to nothing before its edge, or its square shows.
- `ParticleEmitter.TimeScale` 0.02 to 0.05 freezes particles for a silence.

## Bodies of light seen from everywhere
- What is seen along its face must fade: compare the line of sight with the **normal** of the cloth, not with its direction on the floor.
- A curtain of light = a row of upright Beams that share edges. Every piece upright, flat, `Segments = 1`, one height. Waves belong in the picture.
- One long picture over many beams: `TextureLength = times / n` and `SetTextureOffset((i - 1) * times / n + glide)`.
- A sheet that trails the wearer collapses into a line when seen from behind. Keep a ring round them that only lags and leans, and let the trail be two walls that open like a wake.
- Beams sort by the middle of the beam. A dark helper behind the lights must stand far out, or it covers them.
- `ZOffset` shifts a beam on screen when the eye is near. Order close things by place instead.

## Water that really moves
- Simulate the breaking wave offline in 2D (potential flow, boundary integral), bake moments x particles, play it on an `EditableMesh`. Each column along the crest is another moment of the same wave, so it peels. 8,000 points cost about 4 ms; one EditableMesh may have 20,000 triangles.
- Needs the experience setting that allows Mesh / Image APIs.
- Give the mesh its largest bounding box before making the part, or it is culled.
- Foam = a second MeshPart on the same EditableMesh with `AlphaMode = Transparency`, moved 1% towards the eye against flicker.
- The sea ends **under** the sand. Smooth the line where they part, or the tips tear into triangles.
- Spray flipbooks look like pompoms at the end of their life: fade them out by 80%.

## Glass, ice, crystal
- Roblox has no refraction. Render it once: real glass in Cycles, baked COMBINED on the mesh, plus a normal map and a soft emissive map made from the bright parts.
- Shape: six sides, long body, short off-centre tip, slim neighbours that lean away. Fat neighbours of one height look like building blocks. Three sizes: two giants, some middle ones, a carpet of small ones.
- Colour grade in the texture, not with a lamp.
- A lamp shines back as a white square on flat glossy faces. Light a hall of crystal with `Ambient`.
- Breaking pane: about 40 pieces that fit into each other. Cracks grow in jumps, no two long ones equally fast.
- Lines alone look like a wire drawing. Glass also needs a soft gradient, mirrored bands and long lights that slide as the eye moves.
- What stands between eye and wearer turns clear.

## Metal
- Model the outline and thickness, **round the edges first, cut the grooves afterwards**.
- Pure metal in a dark place is black. Half metal shows colour and still shines.
- Emissive takes its colour from the ColorMap: a dark ColorMap with a mask stays black. Paint lit areas into both.

## Skies and far things
- Compute, do not paint. Light round a black hole, aurora folds, cloud bands carried by a wind field: the formula gives the detail that looks filmed.
- On spheres use 3D noise on the unit vector: no seam, no pinched poles.
- Beyond about 900 studs, draw it nearer and smaller. Nobody sees the difference.
- Mirror in ice or still water = the same things once more upside down under a clear sheet (Transparency 0.82) with cracks on it.
- Let the light stand still and the world turn under a second, clear skin that carries night and dusk. Night alpha about 0.90; 0.965 is a hole in the picture.

## Ground under a wearer
- Small, full and with its own maps at about 40 pixels a stud. A wide field looks empty.
- Points stand on a world grid and take their height from their place, the round rim goes with the wearer. So it is small and still at once.
- Put it round the **wearer**, not round the object. One heap at a time.
- Place small things with a dice made from the position, so a spot always looks the same.
- Steps that make things appear: a new one only after real distance (1.9 studs walking, 3.2 running), never more than two at once.

## Explosions
- Flash, ring, fire, splinters, smoke, then a slow settling of 2 s. Splinters start in the same frame as the hit.
- Fire particles: `LightEmission` about 0.3, `Brightness` about 1. At 0.85 and 2 they were white blobs.
- Chips within 4 studs of the lens look like flat paper.

## A drawn look in 3D
- Colour body + black shell + white shell, both shells with inverted normals. Every side gets a line.
- Letters are fat tubes along the strokes. Two drawings of each, swapped four times a second, make the line tremble.

## Making the maps
- Height field first, then colour, normal, roughness and mask from the same field, so all agree.
- Fine detail in the normal map, only the big shape in the mesh.
- Look at a contact sheet of the art before uploading.
