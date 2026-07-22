"""Entry-point based plugin registry."""
from importlib import metadata
from typing import Any, Dict
class PluginRegistry:
    def __init__(self): self._providers: Dict[str,Any]={}
    def register_provider(self, name: str, provider: Any) -> None:
        if name in self._providers: raise ValueError(f'Provider already registered: {name}')
        self._providers[name]=provider
    def get_provider(self, name: str) -> Any: return self._providers[name]
    def discover_entry_points(self, group: str='cfaqm.providers') -> None:
        eps=metadata.entry_points(); selected=eps.select(group=group) if hasattr(eps,'select') else eps.get(group,[])
        for ep in selected: self.register_provider(ep.name, ep.load())
    @property
    def providers(self): return dict(self._providers)
