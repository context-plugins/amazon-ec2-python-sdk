from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class InterfaceTypeLaunchTemplateInstanceSecondaryInterfaceSpecification(str, Enum):
    """The type of secondary interface."""

    SECONDARY = "secondary"

    __str__ = str.__str__


InterfaceTypeLaunchTemplateInstanceSecondaryInterfaceSpecificationOrStr: TypeAlias = Annotated[
    InterfaceTypeLaunchTemplateInstanceSecondaryInterfaceSpecification | str,
    open_enum_validator(InterfaceTypeLaunchTemplateInstanceSecondaryInterfaceSpecification),
]
