from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class TenancyLaunchTemplatePlacement(str, Enum):
    """The tenancy of the instance. An instance with a tenancy of dedicated runs on single-tenant hardware."""

    DEFAULT = "default"
    DEDICATED = "dedicated"
    HOST = "host"

    __str__ = str.__str__


TenancyLaunchTemplatePlacementOrStr: TypeAlias = Annotated[
    TenancyLaunchTemplatePlacement | str, open_enum_validator(TenancyLaunchTemplatePlacement)
]
