from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class CapacityManagerStatusUpdateCapacityManagerOrganizationsAccessResult(str, Enum):
    """The current status of Capacity Manager after the update operation."""

    ENABLED = "enabled"
    DISABLED = "disabled"

    __str__ = str.__str__


CapacityManagerStatusUpdateCapacityManagerOrganizationsAccessResultOrStr: TypeAlias = Annotated[
    CapacityManagerStatusUpdateCapacityManagerOrganizationsAccessResult | str,
    open_enum_validator(CapacityManagerStatusUpdateCapacityManagerOrganizationsAccessResult),
]
