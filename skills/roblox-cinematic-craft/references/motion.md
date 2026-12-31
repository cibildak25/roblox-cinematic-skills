# Bodies with weight

## Written motions, never typed poses
Roblox's own walk with bent arms over it, plus a few typed poses, was called the worst movement ever seen. What replaced it:
- Write where hips, chest, head, feet, hands and blade are at a few moments. Let a solver work out knees, elbows and balance.
- Draw the motion from the side, the front and the game camera **before** it goes into Studio. No motion goes in unseen.
- Feet travel exactly as far as the body. A standing foot keeps its place in the world, the other swings to where it will be needed. Slip under 0.01 studs is possible.

## Acting
- Order: eyes, chest, hips, hands. Hands swing past and come back.
- Weight comes from contact. At a touch the feet stop dead, then hips, chest, arms and head go on one after the other, the knees give, then the push. The thing that was hit answers in the same frame.
- A change in the world must hit the body: when the wind dies, somebody who leaned into it falls forward and catches themselves.
- Effort is shown by failing first.
- A walk is **one** unbroken wave (sines on one phase), never a row of poses. Run a smoothing pass through written poses so they do not stop in each.
- Slow motion slows one clock that everything reads: picture, particles and sound.

## Weapons
- A cut: wind-up the other way, 0.1 s through, 0.03 to 0.09 s still at contact. Every cut of a chain goes further than the last.
- Read the path of the blade from the motion itself, so light and blade agree.
- Ribbons in the plane of the cut vanish from behind, and the player always looks from behind. Add a second ribbon along the path of the point that turns to the eye.
- A flat cut is flat from its first frame to its last: the blade, its broad side and the way home. Measure the angle in the running game.
- A carried weapon says how heavy it is: across the shoulders, dragging in a run.
- Every blow needs its own pause, also out of the air. Test by holding jump and hammering the button. The server checks the pace too.
- Half width about 1/13 of the length looked right for a greatsword.

## Weightless, riding, sitting
- Weightless: every limb has its own slow breath. Arms straight out to both sides is a T pose: always uneven, elbows bent. Never hands beside the ears.
- Turning: faster the smaller the body is.
- Riding a moving mesh: read places from the **drawn** vertices, never from the formula. Follow the surface without its small ripples. Search along one path with one test; extra tests made the rider jump 30 studs for single frames.
- Sitting: knees out **and** down, or the legs read as a box.
- A flight ends on the exact frame of the move that follows. No blend, no snap.

## Soft landings
One function says how deep the surface is at any moment. Feet, ball and camera all read it, so nothing slips. Light, ring and sparks come when it **throws**, not when it is touched. That is what makes it soft.

## Holding things
- A held thing ends in the fist, at the middle of the hand part, never at a fixed offset below it.
- Only the arms change over the normal walk, so the legs keep their own.
- A raised arm goes out to the side, or the sleeve covers the face.
- Joints move after drawing. A prop that must stay in the hands uses the pose of the frame before.

## Springs
Use the exact solution of the spring, not a step per frame, so it moves the same at 30 and 200 fps. Fraktality's `spr` (MIT) shows how.
