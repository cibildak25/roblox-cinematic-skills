# Engine traps

Seen in Roblox Studio and the client in December 2026. The engine changes: check again if something does not match.

## White, missing or late pictures
- A Beam whose texture is not on the graphics card yet is drawn as a plain white sheet. Draw every card once at alpha 0.006 before the film, and switch that off again.
- Pictures in guis are fetched when first drawn. Draw letters at alpha 0.013, or as 3 px specks, from the start.
- A SurfaceAppearance is built only when something is drawn with it. Show the meshes somewhere hidden for a few seconds before they are needed.
- Things taken out of the world come back without their picture for half a second. Hide them behind a wall instead.
- Right after an upload it can take up to 20 minutes until a mesh or picture shows. Wait before hunting a bug.

## Meshes
- An uploaded mesh keeps its own origin. Do not add the middle of its box when placing it.
- `SurfaceAppearance` needs a MeshPart as parent.
- 20,000 triangles is the limit for an EditableMesh and for `CreateMeshPartAsync`.
- Blender shows both sides of a face, Roblox one. Faces that look the wrong way bake black.
- Two meshes on top of each other give dotted lines. Put both materials in one mesh and one picture.
- `Texture` objects on a mesh are projected per side, and the Top side is turned by 180 degrees.
- Clear objects are sorted by their middle. Cut big rings into pieces.

## Images
- Pictures above 1024 px were shrunk, and then every `ImageRectOffset` was wrong. Atlases of 1024 x 1024 at most.
- Keep 5% of a picture empty at the ends, or its mipmaps mix both ends into a line.
- Two tiles overlap by 0.3%, or a line shows.

## Guis
- A SurfaceGui draws nothing beyond its canvas. Swinging letters need free space on every side.
- A ViewportFrame's SurfaceGui must lie in PlayerGui with an `Adornee`. Inside Workspace nothing of it was drawn.
- The top row (about 58 px) belongs to Roblox's own buttons.

## Particles
- Rain and falling streaks: `FacingCameraWorldUp` with an upright picture. `VelocityParallel` laid the streaks on their side.
- An emitter with `Shape = Cylinder` throws sideways.
- An aura close to a body: `LockedToPart = true`.

## Characters
- Lift the wearer with `Humanoid.HipHeight`, never by anchoring. A clone of somebody who wears an aura carries the raised HipHeight: keep the true one in an attribute.
- For a film use a cloned actor on its own stage and leave the real one anchored in place.
- Joints can be Motor6D **or** AnimationConstraint. Support both.
- A big thing under the wearer: move `Humanoid.CameraOffset` down, or the HUD hides it.

## Studio
- Stop Play, then start it, after every change. It keeps the old code.
- Studio minimised = grey recordings and no 3D in captures.
- `PlaybackLoudness` is always 0 in Edit. Measure on the client in Play.
- Never name a module `Name`: `script.Parent.Name` is then the folder's name.
- After rebuilding meshes check the `MeshId` in the running game before judging a picture.
