# drawing-engine

A 3D model in; a plan, a section and two elevations out, as SVG and DXF. Styles are looked up by object name.

```bash
pip install -r requirements.txt
python make_house.py house.glb
python engine.py draw house.glb standard.json --out out
python test_engine.py
```

A learning-size demo, not a CAD product. How it works, what it cannot do and how to grow it: [playbook](../../notes/drawings-from-a-3d-model.md).
