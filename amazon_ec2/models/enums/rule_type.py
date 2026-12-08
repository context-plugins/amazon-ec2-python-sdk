from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class RuleType(str, Enum):
    """The type of CIDR selection rule. Valid values include include for selecting CIDRs that match the conditions, and
    exclude for excluding CIDRs that match the conditions."""

    STATIC_CIDR = "static-cidr"
    IPAM_RESOURCE_CIDR = "ipam-resource-cidr"
    IPAM_POOL_CIDR = "ipam-pool-cidr"

    __str__ = str.__str__


RuleTypeOrStr: TypeAlias = Annotated[RuleType | str, open_enum_validator(RuleType)]
