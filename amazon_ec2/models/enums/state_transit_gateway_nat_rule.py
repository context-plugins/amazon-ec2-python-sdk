from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StateTransitGatewayNatRule(str, Enum):
    """The state of the NAT gateway rule. The possible values are: pending - The transit gateway is applying a change to
    the rule. activated - The rule is in effect because NAT gateway support is enabled for the attachment. deactivated -
    The rule isn't in effect because NAT gateway support is disabled for the attachment."""

    PENDING = "pending"
    ACTIVATED = "activated"
    DEACTIVATED = "deactivated"
    DELETING = "deleting"

    __str__ = str.__str__


StateTransitGatewayNatRuleOrStr: TypeAlias = Annotated[
    StateTransitGatewayNatRule | str, open_enum_validator(StateTransitGatewayNatRule)
]
