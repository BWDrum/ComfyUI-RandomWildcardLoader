"""
Random Wildcard Loader - ComfyUI Custom Node
Loads random wildcard files and combines with user text.
Supports inline wildcard expansion using __wildcard__ syntax.
"""

from .random_wildcard_loader import NODE_CLASS_MAPPINGS, NODE_DISPLAY_NAME_MAPPINGS

WEB_DIRECTORY = "./js"

__all__ = ["NODE_CLASS_MAPPINGS", "NODE_DISPLAY_NAME_MAPPINGS", "WEB_DIRECTORY"]
