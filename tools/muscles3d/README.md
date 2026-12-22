# 3D-spierkaart maken

Maakt `assets/muscles3d/body.bin` uit een plat spierplaatje (voor en achter naast elkaar, `in.png`).
Volgorde, in een lege werkmap met `in.png` en Python met numpy, scipy, pillow en scikit-image:

1. `seg.py`: vlakken herkennen (`g.npy`)
2. `build.py`: spieren in 3D (`mesh.json`, hernoem naar `mesh_base.json`)
3. `limbs.py`: handen en voeten erbij (`mesh.json`)
4. `pack.py <pad>/body.bin`: inpakken; hier staat ook welk spiervlak bij welke van de 16 spiergroepen hoort

`three.module.min.js` is three.js 0.160.0 (MIT), lokaal zodat de app offline werkt.
