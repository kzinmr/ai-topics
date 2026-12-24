---
title: "Animating worlds"
source: "https://openai.com/index/animating-worlds"
blog: "OpenAI News"
date: 2026-12-24
type: article
scrape_status: "manual-recovery (blog-ingest unsaved)"
---

A deeper preview of how artists can use AI to create and refine fully editable animations.
We’re sharing a deeper preview of how artists can use our most advanced models to help them create fully editable animations. One of the things that excites us most about building more intelligent models is the possibility of helping more people make something beautiful. Advances in coding and tool use have made it possible for these models to build and animate entire worlds, while giving artists precise control over everything from the lighting of a scene to the timing of a character’s smile.
Through
OpenAI Voyager
⁠
, we’re giving select companies and research organizations earlier access to these most advanced AI capabilities.
One of the first models in the program is GPT‑Ada, a model that can write code and use professional 3D tools to create the characters, environments, and camera movements that make up an animated film. Because artists can edit each of these elements independently, they can revisit their creative decisions throughout production, experiment with different directions, and preserve the details of a scene they want to keep.
The opening film and the following studies offer a first look at how artists can use our models for animation. Each study explores a different aspect of the creative process, from building detailed environments and animating characters to experimenting with composition, lighting, and camera movement.
Building an animated world requires reasoning about how objects move, how light interacts with different materials, and how changes in one part of a scene affect everything around it. Our models can use code to simulate these interactions.
The same underlying 3D world can be adapted for other creative projects.
In game development
⁠
, for example, we’ve used GPT‑Ada to turn the world of an animated film into a playable game, giving players the freedom to explore environments and interact with characters beyond the original story.
Example direction
Carry a red scarf from a market stall to a mountain goat’s horns.
Drape
scarf/
costume.py
:27
26
def draw(
s,
times):
27
p,
q =
map(
cloth,
times)
28
n,
m =
normals(
p),
normals(
q)
29
s
.mesh(
p,
TRI,
mat,
end=q,
normal=n,
normal_end=m,
uv=UV)
Drape
scarf/
costume.py
:29
26
def draw(
s,
times):
27
p,
q =
map(
cloth,
times)
28
n,
m =
normals(
p),
normals(
q)
29
s
.mesh(
p,
TRI,
mat,
end=q,
normal=n,
normal_end=m,
uv=UV)
Camera
shot.py
:211
208
def eye(
t):
210
at =
_boom(
t)
211
az,
el =
np
.radians(
_head(
t))
215
focal =
_zoom(
t) / 36.
Ikat pattern
scarf/
costume.py
:10
9
def scarf(
s):
10
color,
feature =
ikat
.swatch(
)
Example direction
Carry a red scarf from a market stall to a mountain goat’s horns.
Drape
scarf/
costume.py
26
def draw(
s,
times):
27
p,
q =
map(
cloth,
times)
28
n,
m =
normals(
p),
normals(
q)
29
s
.mesh(
p,
TRI,
mat,
end=q,
normal=n,
normal_end=m,
uv=UV)
Camera
shot.py
208
def eye(
t):
210
at =
_boom(
t)
211
az,
el =
np
.radians(
_head(
t))
215
focal =
_zoom(
t) / 36.
Ikat pattern
scarf/
costume.py
9
def scarf(
s):
10
color,
feature =
ikat
.swatch(
)
Scene
Materials
Film
Scene
Materials
Film
GPT‑Ada choreographed the forces acting on the scarf, and the physics simulation worked out how the fabric would respond throughout its journey. Even the moment it catches on the goat’s horns happens within that same continuous simulation.
Example direction
Follow a handrail down to a city beneath the ice.
Handrails
shot/
rail.cpp
:440
440
barrier(
r,
in);
441
barrier(
r,
out);
Handrails
shot/
rail.cpp
:441
440
barrier(
r,
in);
441
barrier(
r,
out);
Platform
shot/
station.cpp
:396
395
Station kit(
s);
396
kit
.build(
Build(
a),
portSign(
s));
397
a
.finish(
s)
.place(
s,
translate(
{
-1
7,
14,
268})*rotateZ(
8*deg));
Camera
camera.py
:200
196
lens =
zoom_at(
t) * breathing
200
return Camera(
track(
t),
rotation,
201
lens=lens,
aperture=
lens/5.,
inv_focus=focus)
Ice walls
shot/
ice.cpp
:16
15
return scene
.add(
Material{
16
.inside=
Medium::ice,
.shader=
Shader::wall
17
});
Example direction
Follow a handrail down to a city beneath the ice.
Handrails
shot/
rail.cpp
440
barrier(
r,
in);
441
barrier(
r,
out);
Platform
shot/
station.cpp
395
Station kit(
s);
396
kit
.build(
Build(
a),
portSign(
s));
397
a
.finish(
s)
.place(
s,
translate(
{
-1
7,
14,
268})*rotateZ(
8*deg));
Camera
camera.py
196
lens =
zoom_at(
t) * breathing
200
return Camera(
track(
t),
rotation,
201
lens=lens,
aperture=
lens/5.,
inv_focus=focus)
Ice walls
shot/
ice.cpp
15
return scene
.add(
Material{
16
.inside=
Medium::ice,
.shader=
Shader::wall
17
});
Scene
Materials
Film
Scene
Materials
Film
GPT‑Ada simulated underwater currents across 9 million grid cells to calculate how bubbles move through the lift’s wake. It also traced how light bends and reflects at both surfaces of a glass window.
Example direction
Start with a drop of dew and pull back to reveal a city in the clouds.
Leaf blade
dew/
macro.py
:27
27
hem
.tailor(
leaf,
mark)
28
v =
Varnish(
leaf,
mark)
29
p,
rel,
n,
tris =
blade
.mesh(
leaf)
Leaf blade
dew/
macro.py
:29
27
hem
.tailor(
leaf,
mark)
28
v =
Varnish(
leaf,
mark)
29
p,
rel,
n,
tris =
blade
.mesh(
leaf)
Focus
world/
glide.py
:119
117
def camera(
t):
119
D =
focus(
t)
123
return Camera
.lens(
position(
t),
basis,
mm=mm,
focus=
1/D,
fstop=
mm/aperture)
Droplet
dew/
skin.py
:204
202
M =
poise
.matrix(
poise
.times)
203
for i,
s in enumerate(
take):
204
s
.place(
B,
f'meniscus{i}',
M,
poise
.times)
Example direction
Start with a drop of dew and pull back to reveal a city in the clouds.
Leaf blade
dew/
macro.py
27
hem
.tailor(
leaf,
mark)
28
v =
Varnish(
leaf,
mark)
29
p,
rel,
n,
tris =
blade
.mesh(
leaf)
Focus
world/
glide.py
117
def camera(
t):
119
D =
focus(
t)
123
return Camera
.lens(
position(
t),
basis,
mm=mm,
focus=
1/D,
fstop=
mm/aperture)
Droplet
dew/
skin.py
202
M =
poise
.matrix(
poise
.times)
203
for i,
s in enumerate(
take):
204
s
.place(
B,
f'meniscus{i}',
M,
poise
.times)
Scene
Materials
Film
Scene
Materials
Film
To capture the moment a raindrop breaks free, the model simulated gravity and surface tension at a resolution of 0.14 millimeters, even accounting for how the wind impacts the leaf’s bend.
Example direction
Give two birds a place to nest inside a rusting machine.
Housing
refuge/
mech/
collar.py
:84
80
# The cassette. Hard plane underneath to mount to
84
case =
g
.plate(
body,
.171,
.019,
rounding=
.038,
pitch=
.060)
Fastener
refuge/
mech/
collar.py
:128
128
foot
.add(
g
.lathe(
shoulder,
rounding=
.0008,
segments=38),
'ore')
129
foot
.bolts(
[[0,
0,
.039]],
.026,
"zinc")
Fastener
refuge/
mech/
collar.py
:129
128
foot
.add(
g
.lathe(
shoulder,
rounding=
.0008,
segments=38),
'ore')
129
foot
.bolts(
[[0,
0,
.039]],
.026,
"zinc")
Raindrop
refuge/
rain.py
:23
23
Bolt =
np
.array(
[
-.
61755,
-.
89157,
.5585])
84
def _center(
h,
x,
y):
85
return Bolt + np
.array(
[x,
y,
-h
])*.001
Raindrop
refuge/
rain.py
:85
23
Bolt =
np
.array(
[
-.
61755,
-.
89157,
.5585])
84
def _center(
h,
x,
y):
85
return Bolt + np
.array(
[x,
y,
-h
])*.001
Example direction
Give two birds a place to nest inside a rusting machine.
Housing
refuge/
mech/
collar.py
80
# The cassette. Hard plane underneath to mount to
84
case =
g
.plate(
body,
.171,
.019,
rounding=
.038,
pitch=
.060)
Fastener
refuge/
mech/
collar.py
128
foot
.add(
g
.lathe(
shoulder,
rounding=
.0008,
segments=38),
'ore')
129
foot
.bolts(
[[0,
0,
.039]],
.026,
"zinc")
Raindrop
refuge/
rain.py
23
Bolt =
np
.array(
[
-.
61755,
-.
89157,
.5585])
84
def _center(
h,
x,
y):
85
return Bolt + np
.array(
[x,
y,
-h
])*.001
Scene
Materials
Film
Scene
Materials
Film
GPT‑Ada was able to visualize the nesting material across four types of simulated fibers, each with its own stiffness and air resistance.
Example direction
Send a space station falling through Jupiter’s clouds.
Station wheel
fall/
station.py
:36
35
b =
Builder(
stock)
36
b
.install(
wheel
.ring)
37
self
.hoop =
b
.group(
)
Spokes
fall/
station.py
:41
39
b =
Builder(
stock)
40
b
.install(
hub
.rotor)
41
self
.spokes =
bend
.spokes(
b
.group(
))
Sails
fall/
station.py
:70
68
self
.chassis
.add(
g,
t0,
t1)
69
for i in range(
3):
70
g
.place(
self
.sails
.wing(
i,
t0,
t1))
Atmosphere
fall/
production.py
:82
80
self
.station =
station
.Station(
)
82
self
.planet =
atmos
.create(
device,
quality
.bake,
palette
.air,
palette
.pigments)
Example direction
Send a space station falling through Jupiter’s clouds.
Station wheel
fall/
station.py
35
b =
Builder(
stock)
36
b
.install(
wheel
.ring)
37
self
.hoop =
b
.group(
)
Spokes
fall/
station.py
39
b =
Builder(
stock)
40
b
.install(
hub
.rotor)
41
self
.spokes =
bend
.spokes(
b
.group(
))
Sails
fall/
station.py
68
self
.chassis
.add(
g,
t0,
t1)
69
for i in range(
3):
70
g
.place(
self
.sails
.wing(
i,
t0,
t1))
Atmosphere
fall/
production.py
80
self
.station =
station
.Station(
)
82
self
.planet =
atmos
.create(
device,
quality
.bake,
palette
.air,
palette
.pigments)
Scene
Materials
Film
Scene
Materials
Film
GPT‑Ada calculated more than 12 million simulated light paths to render how the lightning illuminated the clouds. The model also calculated the sail’s speed and spin at the instant it broke loose, simulating how it would tumble.
Artists can go back and forth with GPT‑Ada as a scene takes shape, input their visual designs, describing what they have in mind, reviewing the results, and refining individual details through follow-up prompts.
In one animation, we asked GPT‑Ada to imagine the world from a dinosaur’s point of view. From there, we explored changes to the lighting, weather, camera angles, and even the dinosaur’s appearance. Artists can keep refining the same scene through conversation or take over and edit it by hand.
Light the valley at sunset.
01: Sunset
02: Trees
03: Rain
04: Red dust
05: Snow and feathers
06: Copper spines
07: Three horns
08: Horn and frill
09: Blue markings
10: Eye close-up
11: Metal armor
01: Sunset
02: Trees
03: Rain
04: Red dust
05: Snow and feathers
06: Copper spines
07: Three horns
08: Horn and frill
09: Blue markings
10: Eye close-up
11: Metal armor
01: Sunset
02: Trees
03: Rain
04: Red dust
05: Snow and feathers
06: Copper spines
07: Three horns
08: Horn and frill
09: Blue markings
10: Eye close-up
11: Metal armor
The Carry
Salt approaches Bell as the landscape changes. Salt becomes a Triceratops, grows a single curved horn and finally appears as a machine.
Light the valley at sunset.
Fill the valley with trees.
Bring in a rainstorm.
Sweep red dust across the dunes.
Add snow and a feathered crest.
Add copper spines to the crest.
Give the dinosaur three horns.
Give it a curved horn and a frill.
Paint the markings blue.
Zoom in on the eye.
Make the dinosaur mechanical.
The same ability to reason about what’s happening in a scene extends to sound, helping match sound effects to the action on screen, down to the timing and physics of each movement. Artists can use prompts to experiment with different sounds, then fine-tune individual details by hand.
Animators have helped shape this research from the beginning, showing us where our models are useful and where they fall short.
As we continue this research, we want to understand how these capabilities can help individual artists and small teams take on projects that were previously beyond their reach, and give artists more freedom to experiment throughout production.
We’re continuing that work with partners interested in exploring and shaping these capabilities with us through
OpenAI Voyager
⁠
. If you’re interested in exploring how our latest models could support your work in animation and film,
we’d love to hear from you
⁠
.