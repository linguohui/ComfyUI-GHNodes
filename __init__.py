from .nodes.vram_node import PurgeVRAMNode

NODE_CLASS_MAPPINGS = {
    "PurgeVRAMNode": PurgeVRAMNode,
}

NODE_DISPLAY_NAME_MAPPINGS = {
    "PurgeVRAMNode":"PurgeVRAMNode",
}

__all__ = ["NODE_CLASS_MAPPINGS", "NODE_DISPLAY_NAME_MAPPINGS"]
