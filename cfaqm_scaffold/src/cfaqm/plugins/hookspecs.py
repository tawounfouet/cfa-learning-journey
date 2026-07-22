"""Pluggy hook specifications."""
import pluggy
hookspec=pluggy.HookspecMarker('cfaqm'); hookimpl=pluggy.HookimplMarker('cfaqm')
class CFAQMHookSpecs:
    @hookspec
    def register_data_providers(self, registry): """Register provider factories."""
