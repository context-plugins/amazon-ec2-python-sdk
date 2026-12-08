from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class Tier(str, Enum):
    """IPAM is offered in a Free Tier and an Advanced Tier. For more information about the features available in each
    tier and the costs associated with the tiers, see Amazon VPC pricing > IPAM tab."""

    FREE = "free"
    ADVANCED = "advanced"

    __str__ = str.__str__


TierOrStr: TypeAlias = Annotated[Tier | str, open_enum_validator(Tier)]
