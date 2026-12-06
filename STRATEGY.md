# Strategy — Draw the Cutest Puppy

Goal: win pairwise "aww at first glance" votes from a vision judge.

Approach: a front-facing cartoon puppy face drawn entirely with code (pure
Python stdlib, no libraries, no network). Big round head, oversized dark eyes
with white highlights, floppy ears, pink tongue out, blush cheeks, red collar
with a gold tag — the classic cute-puppy feature stack, centred and large in
frame so the charm reads at thumbnail size.

Craft: warm cream background with soft polka dots and small hearts; 2x
supersampled edges for smooth shapes; all parameters in one place so the
composition can be tuned by eye.

Risk: a procedural drawing can look flat next to richer entries; mitigated by
keeping the face huge, the eyes glossy, and the palette warm and simple.
