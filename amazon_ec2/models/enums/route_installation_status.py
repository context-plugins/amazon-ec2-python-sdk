from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class RouteInstallationStatus(str, Enum):
    """The current installation status of the route in the route table."""

    INSTALLED = "installed"
    REJECTED = "rejected"

    __str__ = str.__str__


RouteInstallationStatusOrStr: TypeAlias = Annotated[
    RouteInstallationStatus | str, open_enum_validator(RouteInstallationStatus)
]
