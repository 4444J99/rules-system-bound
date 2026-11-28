"""rules-system-bound: Living Container Framework."""

from importlib.metadata import PackageNotFoundError, version

from .config import Config, get_config
from .container import Container, ContainmentRules
from .idealization import (
    IdealizationManager,
    IdealizationType,
    IdealizedForm,
    approximate,
    co_constitute,
    project,
    reflect,
    refract,
)
from .interaction import Interaction, InteractionEmergence, System

try:
    __version__ = version("rules-system-bound")
except PackageNotFoundError:
    __version__ = "0.1.0"

__all__ = [
    "Config",
    "Container",
    "ContainmentRules",
    "IdealizationManager",
    "IdealizationType",
    "IdealizedForm",
    "Interaction",
    "InteractionEmergence",
    "System",
    "__version__",
    "approximate",
    "co_constitute",
    "get_config",
    "project",
    "reflect",
    "refract",
]
