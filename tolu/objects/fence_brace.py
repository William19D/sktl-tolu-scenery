"""Fence section whose post has two struts, one of every ten."""
import importlib.util
import os

from aptkit.mesh import PROTOTYPE, Mesh

_s = importlib.util.spec_from_file_location("sktl_fence", os.path.join(os.path.dirname(os.path.abspath(__file__)), "fence_section.py"))
fence = importlib.util.module_from_spec(_s)
_s.loader.exec_module(fence)


def build(ap):
    m = Mesh("fence_brace", PROTOTYPE + "fence_brace")
    fence.section(m, True)
    m.done()
