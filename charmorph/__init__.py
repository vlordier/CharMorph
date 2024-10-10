# ##### BEGIN GPL LICENSE BLOCK #####
#
#  This program is free software; you can redistribute it and/or
#  modify it under the terms of the GNU General Public License
#  as published by the Free Software Foundation; either version 3
#  of the License, or (at your option) any later version.
#
#  This program is distributed in the hope that it will be useful,
#  but WITHOUT ANY WARRANTY; without even the implied warranty of
#  MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.  See the
#  GNU General Public License for more details.
#
#  You should have received a copy of the GNU General Public License
#  along with this program; if not, write to the Free Software Foundation,
#  Inc., 51 Franklin Street, Fifth Floor, Boston, MA 02110-1301, USA.
#
# ##### END GPL LICENSE BLOCK #####
#
# Copyright (C) 2020 Michael Vigovsky

import logging

import bpy  # pylint: disable=import-error

from . import ui
from .core import assets, morphing, rigging
from .editors import file_io, pose_editor
from .third_party.updater import ops as updater_ops
from .utils import common

logger = logging.getLogger(__name__)

bl_info = {
    "name": "CharMorph",
    "author": "Michael Vigovsky",
    "version": (0, 3, 5),
    "blender": (4, 1, 0),
    "location": "View3D > Tools > CharMorph",
    "description": "Character creation and morphing, cloth fitting and rigging tools",
    "wiki_url": "",
    "tracker_url": "https://github.com/Upliner/CharMorph/issues",
    "category": "Characters",
}
VERSION_ANNEX = ""

owner = object()


class VIEW3D_PT_CharMorph(bpy.types.Panel):
    bl_idname = "VIEW3D_PT_CharMorph"
    bl_label = "".join(
        (
            "CharMorph ",
            ".".join(str(item) for item in bl_info["version"]),
            VERSION_ANNEX,
        )
    )
    bl_space_type = "VIEW_3D"
    bl_region_type = "UI"
    bl_category = "CharMorph"

    def draw(self, context):
        ui.panels.draw_main_panel(self, context)


modules = (
    ui,
    morphing,
    assets,
    rigging,
    file_io,
    pose_editor,
    common,
    updater_ops,
)


def register():
    for module in modules:
        if hasattr(module, "register"):
            module.register()

    updater_ops.register(bl_info)


def unregister():
    for module in reversed(modules):
        if hasattr(module, "unregister"):
            module.unregister()


if __name__ == "__main__":
    register()
