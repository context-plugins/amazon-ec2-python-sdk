from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class VpcPeeringEnable(str, Enum):
    """Specifies whether to exclude VPC peering connection resource from account-level encryption enforcement."""

    ENABLE = "enable"
    DISABLE = "disable"

    __str__ = str.__str__


VpcPeeringEnableOrStr: TypeAlias = Annotated[VpcPeeringEnable | str, open_enum_validator(VpcPeeringEnable)]
