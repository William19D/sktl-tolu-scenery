"""Two metres of the ixora hedge beside the paths: 0.95 m high, orange flowers (video of 2024)."""
import importlib.util
import os

from aptkit.mesh import PROTOTYPE, Mesh

_s = importlib.util.spec_from_file_location("sktl_plants", os.path.join(os.path.dirname(os.path.abspath(__file__)), "plants.py"))
plants = importlib.util.module_from_spec(_s)
_s.loader.exec_module(plants)



def build(ap):
    m = Mesh("hedge_ixora", PROTOTYPE + "hedge_ixora")
    plants.hedge(m, 2.06, .95, .95, ("leaf_core", "leaf_dark", "leaf", "leaf", "leaf_olive"), ("flower_orange", "flower_red"), 3, 470, .15)
    m.done(35)
