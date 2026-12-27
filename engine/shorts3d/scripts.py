# (line, image prompt, camera move, fx, badge)
BOY="a teenage boy with short straight brown hair and a plain gray hoodie"
RAIN="a teenage boy with short straight brown hair and a red rain jacket"
AST="a young astronaut with short straight brown hair in a white spacesuit with an orange stripe"
MARS="a young astronaut with short straight brown hair in a white spacesuit with red patches"
SUB="a teenage boy with short straight brown hair and a navy blue jumpsuit"
S={
"s1":{"title":"He Saw a Person. It Was a Street Sign.","mood":"dark","L":[
("I've been awake for four days. And there's a person standing on that corner.",f"over the shoulder view of {BOY}, from behind, on an empty foggy street at night, looking at a tall thin dark human figure standing far away under a street lamp","in","fog","DAY 4"),
("I walk closer. He isn't moving.",f"close up portrait of {BOY}, tired red eyes with dark circles, scared face, foggy street lamp glow behind him, night","in","fog","DAY 4"),
("It's a street sign.","a single tall street sign on a metal pole on a foggy empty street corner at night, lit by a street lamp, nobody around","punch","fog","DAY 4"),
("This really happened to Randy Gardner, a teenager who went eleven days without sleep.","a 1960s teenage boy with short neat hair and a striped shirt sitting awake on the edge of his bed at night, lamp light, retro bedroom","right","dust",""),
("The same night, he was convinced he was a famous football star.","a 1960s teenage boy in pajamas standing proudly in his bedroom, holding a football, his giant shadow on the wall behind him","up","dust","DAY 4"),
("On day five, he saw a path through a forest. That wasn't there.","a dark hallway inside a house turning into a glowing green forest path with trees, magical, eerie","in","motes","DAY 5"),
("On day eleven, they asked him to count down from a hundred by sevens.","a doctor in a white coat holding a clipboard facing a very tired teenage boy sitting on a chair, 1960s clinic room","left","dust","DAY 11"),
("He got to sixty five, and stopped.","close up of a very tired teenage boy with a blank empty stare, 1960s clinic room, soft light","in","dust","DAY 11"),
("They asked him why. He forgot what he was doing.","a glowing human brain floating in darkness with parts of it switching off, tiny lights fading","out","motes","DAY 11"),
("What's scarier? One, seeing things. Two, forgetting everything.",f"{BOY} standing on a foggy street at night looking back at the camera, a tall thin dark figure under a street lamp far behind him","in","fog",""),
]},
"s2":{"title":"Falling Into a Black Hole, Seen From the Ship","mood":"dark","L":[
("I'm falling into a black hole. And my crew will never see it happen.",f"{AST} floating with arms out, falling toward a giant black hole with a glowing orange ring, epic scale, seen from above","in","stars",""),
("To me, I'm falling faster and faster.",f"close up of {AST} inside a helmet, wide scared eyes, orange light streaks reflecting on the visor","in","stars","MY VIEW"),
("But from the ship, I'm slowing down.","two astronauts seen from behind looking out of a big round spaceship window at a distant black hole with a glowing orange ring","right","stars","THEIR VIEW"),
("My wave goodbye takes minutes. Then hours.",f"{AST} floating in deep space waving one hand at the camera, a glowing orange ring of light behind","left","stars","THEIR VIEW"),
("Then I turn red, and I start to fade.",f"{AST} floating in dark space lit by deep red light, fading into shadow, faint silhouette","out","stars","THEIR VIEW"),
("Because gravity this strong stretches time. And it stretches light.","a glowing grid of space bending down into a deep funnel, a black sphere at the bottom, golden light curving around it","in","stars",""),
("To them, I freeze at the edge forever.",f"a tiny astronaut silhouette frozen in front of the enormous glowing edge of a black hole","in","stars","THEIR VIEW"),
("But I already crossed it.",f"{AST} floating inside total darkness, a small bright circle of stars far above, lonely","punch","stars","MY VIEW"),
("And if it's big enough, I wouldn't feel a thing.",f"close up of {AST} inside a helmet, calm amazed face, soft blue starlight on the visor","in","stars","MY VIEW"),
("Last look. One, back at the ship. Two, down into the dark.",f"{AST} floating between a small white spaceship far above and a giant black hole with a glowing orange ring below","out","stars",""),
]},
"s3":{"title":"If Your Hair Does This Outside, Run","mood":"dark","L":[
("If your hair ever does this outside, you may only have seconds.",f"close up portrait of {RAIN}, his hair standing straight up on end, scared face, dark purple storm clouds behind him","in","rain",""),
("Mine just did.",f"{RAIN} standing alone in an open green field, hair standing straight up, huge dark storm cloud above, wide shot","punch","rain",""),
("The storm above is pulling electric charge up through my body.",f"{RAIN} in an open field with thin glowing blue sparks rising from his head toward a dark storm cloud","up","sparks",""),
("My friend yells, crouch down!","a teenage girl in a yellow rain jacket crouching low in a green field with her hands over her head, dark storm sky","left","rain",""),
("That's old advice. The Weather Service dropped it in 2008.","an old faded paper safety poster on a wooden notice board in the rain, stormy light","in","rain",""),
("Crouching doesn't really protect you. So I run.",f"{RAIN} running fast across a green field in the rain toward the camera, determined scared face, storm clouds","in","rain",""),
("Not under the tree. Lightning can hit it, and jump sideways into me.","a big lone tree in a field being hit by a bright lightning bolt, glowing sparks, dark storm","right","flash",""),
("I need a real building. Or a car with a metal roof.","a blue family car parked beside a green field in heavy rain, headlights on, dark storm sky","in","rain",""),
("I slam the door. And the whole field lights up.",f"{RAIN} inside a car looking out of the rain covered window, bright lightning flash outside","punch","flash",""),
("One, you knew that. Two, you would have crouched.","a giant bright lightning bolt striking an empty green field at night, dramatic, a small car in the distance","out","flash",""),
]},
"s4":{"title":"The Window Cracked 30,000 Feet Down","mood":"dark","L":[
("I'm thirty thousand feet under the ocean. And something just cracked.",f"{SUB} inside a tiny round submarine cabin full of glowing dials, terrified face, small dark round window behind him, red light","shake","snow","30,000 FT"),
("This exact thing happened to two explorers in 1960.","two 1960s explorers in warm jackets squeezed inside a tiny round metal cabin with dials, worried faces, dim light","right","dust","1960"),
("They were trying to be the first people to reach the deepest place on Earth.","a small round metal cabin hanging under a long white and orange submarine vessel, sinking into dark blue ocean, 1960","down","snow","1960"),
("Then, a bang. The whole vessel shook.","close up of old round pressure gauges with shaking needles inside a dark metal cabin, red light","shake","dust","30,000 FT"),
("Outside, there's about six tons of water on every square inch.","a small submarine with one light, tiny in an enormous pitch black ocean trench","in","snow","30,000 FT"),
("If their cabin had failed, they'd never have known.","close up of a 1960s explorer with a mustache-free face, sweating, looking up in fear, dim red light, metal cabin","in","dust","30,000 FT"),
("They could turn back. They kept going down.","a submarine light beam shining down into endless black water, deep trench walls","down","snow","33,000 FT"),
("And they made it. Almost seven miles deep.","a small round submarine cabin resting on a pale sandy sea floor in total darkness, a cloud of silt rising in its light","out","snow","35,800 FT"),
("The crack was a window, right outside their cabin.","a thick round glass porthole with a big branching crack in it, dark blue water behind it, metal frame with bolts","punch","snow",""),
("One, you keep going. Two, you turn back.",f"{SUB} inside a tiny round submarine cabin, hand on a big lever, nervous face, looking at the camera","in","snow",""),
]},
"s5":{"title":"Your Spit Would Boil on Mars","mood":"dark","L":[
("My suit just lost its air on Mars. I have about ten seconds.",f"{MARS} on the red desert of Mars, grabbing a broken air hose spraying white gas, panicked face in the helmet","shake","dust","0:10"),
("The spit on my tongue is starting to boil.",f"extreme close up of {MARS} inside a helmet, mouth open in shock, tiny bubbles and white vapor, red desert reflection","in","motes","0:08"),
("It's not hot. It's freezing. The air's just too thin.","a glass of water bubbling and boiling on a frosty red rock on the surface of Mars, steam rising","right","dust","0:06"),
("And we know how it feels, because it happened to a real person.","a 1960s space suit standing empty inside a big round metal vacuum chamber, dramatic light","in","dust",""),
("In 1966, a NASA volunteer was testing a suit in a vacuum chamber.","a man in a silver 1960s space suit with a clear helmet standing inside a big round metal test chamber","left","dust","1966"),
("His air hose came off.","close up of a disconnected air hose swinging next to a silver space suit, white gas leaking, metal chamber","punch","dust","1966"),
("The last thing he felt was his spit bubbling. Then, black.","close up of a man's face inside a clear 1960s space helmet, eyes closing, blue light, fog on the glass","in","motes","1966"),
("They rushed the air back in. He woke up, and he was fine.","a man in a silver space suit sitting on the floor of a metal chamber, helmet off, smiling with relief, two engineers in white shirts helping him","out","dust","1966"),
("But on Mars, nobody's there to turn the air back on.",f"{MARS} kneeling alone, tiny, in an enormous empty red desert on Mars, small sun, very wide shot","out","dust","0:01"),
("One, you'd still go to Mars. Two, no chance.",f"{MARS} standing on the red desert of Mars looking at the camera, a tiny blue star in the sky","in","dust",""),
]},
}

def fix(k,i,pr):
    x=list(S[k]['L'][i]); x[1]=pr; S[k]['L'][i]=tuple(x)
fix('s1',0,"a tall thin dark shadow figure standing completely still under a street lamp on an empty foggy street at night, eerie, wide shot")
fix('s1',6,"a serious doctor in a white coat holding a clipboard, 1960s clinic room")
fix('s1',9,f"{BOY} looking back over his shoulder, scared, empty foggy street at night, street lamp")
fix('s2',2,f"{AST} seen from behind, looking out of a big round spaceship window at a distant black hole with a glowing orange ring")
fix('s2',9,"a tiny white spaceship high above a giant black hole with a glowing orange ring, deep space, epic scale")
fix('s4',1,"a 1960s explorer man in a warm brown jacket sitting inside a tiny round metal cabin with dials, worried face, dim light")
fix('s4',2,"a long white and orange 1960s submarine sinking down into deep dark blue ocean, bubbles")
fix('s4',5,"close up of a 1960s explorer man in a warm brown jacket, sweating, looking up in fear, dim red light, metal cabin")
fix('s5',7,"a man in a silver space suit sitting on the floor of a metal room, helmet off, smiling with relief")
fix('s3',9,"a giant bright lightning bolt striking an empty green field at night, dramatic storm")
SP="a teenage boy with wild brown hair standing straight up on end like static electricity, wearing a red jacket"
fix('s1',2,"a tall blank green street name sign on a thin metal pole, empty foggy street corner at night")
fix('s1',4,"a tall teenage boy wearing a red american football helmet and a red football jersey, standing proudly in his bedroom at night")
fix('s1',5,"an open bedroom door leading into a misty green forest path with tall trees, magical, eerie glow")
fix('s1',6,"an old doctor in a white coat with glasses, writing notes, 1960s clinic room")
fix('s2',1,f"portrait of {AST}, scared, orange light on his face, space behind him")
fix('s2',5,"a perfectly black sphere in space with bright golden light bending around it in thin rings, stars stretched into arcs")
fix('s2',6,"a tiny astronaut silhouette floating in front of a colossal glowing orange ring of fire in black space, very wide shot")
fix('s2',7,"a tiny astronaut floating alone in pure darkness, one small bright circle of stars far above him, very wide shot")
fix('s2',8,f"portrait of {AST}, calm amazed face, soft blue starlight, dark space")
fix('s2',9,f"{AST} floating in space seen from behind, looking down at a colossal black hole with a glowing orange ring")
fix('s3',0,f"portrait of {SP}, scared, dark purple storm clouds behind him")
fix('s3',1,f"{SP}, standing in an open grass field, dark storm clouds above, full body")
fix('s3',2,f"{SP}, glowing blue electric sparks crackling around his head, dark night storm sky")
fix('s3',4,"an old dusty television with a storm cloud symbol on the screen, in a dark 1990s living room, rain on the window")
fix('s3',5,"a teenage boy with brown hair wearing a red jacket and blue jeans, running fast toward the camera in the rain, dark storm clouds")
fix('s3',9,"a giant white lightning bolt striking a dark field, purple night storm sky")
fix('s4',0,f"{SUB} sitting inside a tiny round submarine cabin, terrified, red warning light, glowing dials")
fix('s4',2,"underwater view of a white and orange submarine sinking deep below the surface into dark blue water, bubbles rising")
fix('s4',6,"a small submarine shining a bright light beam straight down into an endless black underwater canyon")
fix('s4',8,"a round submarine window with badly cracked glass, white spiderweb cracks, dark blue water outside, metal frame with bolts")
fix('s5',0,f"{MARS} on the red desert of Mars, panicking, white gas spraying out of his suit, arms up")
fix('s5',1,f"portrait of {MARS}, shocked, mouth open, white steam around his face, red desert behind")
fix('s5',2,"a drinking glass full of bubbling boiling water standing on a red rock on Mars, steam rising, frost")
fix('s5',5,"a loose orange air hose on a metal floor spraying white gas from its open end")
fix('s5',6,"portrait of a man wearing a silver space suit and a clear round helmet, eyes closed, unconscious, blue light")
fix('s5',7,"a smiling relieved man with messy hair, no helmet, sitting with a blanket around his shoulders, 1960s laboratory")
H="a cartoon boy whose long brown hair is all standing straight up vertically above his head, static electricity hair raised, like touching a static ball, red jacket"
fix('s3',0,H+", scared face, dark purple storm clouds")
fix('s3',1,H+", grass field, grey storm sky")
fix('s3',5,"side view of a boy with brown hair in a red jacket sprinting through rain, dark storm clouds, motion")
fix('s2',6,"a tiny white spacesuit silhouette frozen in front of a colossal glowing orange ring of light in black space, epic scale")
fix('s2',7,"a tiny white spacesuit drifting alone in total darkness, a small bright circle of stars far above, epic scale")
fix('s2',7,f"{AST} floating alone in total darkness, worried face lit by faint blue light, black background, few stars")
