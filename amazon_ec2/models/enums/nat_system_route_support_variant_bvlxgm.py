from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class NatSystemRouteSupportVariantBvlxgm(str, Enum):
    """Specifies whether the transit gateway installs routes for the NAT CIDRs in the route tables to which the
    attachment propagates. For VPC attachments, the transit gateway always installs these routes. You can enable or
    disable this option only for Amazon Web Services Direct Connect gateway attachments and Site-to-Site VPN attachments
    that use dynamic routing. For these attachments, the default is enable. If you omit this parameter, the current
    value doesn't change."""

    ENABLE = "enable"
    DISABLE = "disable"

    __str__ = str.__str__


NatSystemRouteSupportVariantBvlxgmOrStr: TypeAlias = Annotated[
    NatSystemRouteSupportVariantBvlxgm | str, open_enum_validator(NatSystemRouteSupportVariantBvlxgm)
]
