# ASP Sticky Histoire Factory

GitHub cloud par animated story video banane ki factory. TOI Histoire skill engine
(flat ink-line people, bright 3D cartoon places, cinematic camera, Hindi voice,
own music + soft SFX) + ASP Motion character lock.

## Character lock (badalna mat)
- Yellow Hero: yellow sticky, laal scarf, kaale oval joote, bada gol sir, kaala outline
- Teal Friend: teal sticky, peela scarf, kaale oval joote, bada gol sir, kaala outline
- Villain: kaala blocky horned, limbs torso sockets se jude
- Heroes ke beech >=1.1 unit, fight mein >=1.6, pair zameen par (y>=0), koi clipping nahi
- Poora lock: `config/characters.json`

## Episode
`episodes/current_episode.json` — 60s emotional fighting, bina comedy/dialogue,
camera beats aur SFX rules ke saath.

## Chalana
Local: `python3 scripts/kahani.py setup --bina-awaaz` phir
`python3 scripts/kahani.py photo examples/namoona 1 6 12`
GitHub: Actions -> Render Sticky Story -> Run workflow. Video artifact mein milega.

Note: engine ka native format 16:9 hai; 9:16 vertical ke liye camera framing
episode ke hisaab se adjust karna padta hai. Asset packs `assets/*.b64.*`
mein hain, workflow unhe restore karta hai.
