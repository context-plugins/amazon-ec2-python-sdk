from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class SecurityGroupReferencingSupportModifyTransitGatewayVpcAttachmentRequestOptions(str, Enum):
    """Enables you to reference a security group across VPCs attached to a transit gateway to simplify security group
    management. This option is disabled by default. For more information about security group referencing, see Security
    group referencing in the Amazon Web Services Transit Gateways Guide."""

    ENABLE = "enable"
    DISABLE = "disable"

    __str__ = str.__str__


SecurityGroupReferencingSupportModifyTransitGatewayVpcAttachmentRequestOptionsOrStr: TypeAlias = Annotated[
    SecurityGroupReferencingSupportModifyTransitGatewayVpcAttachmentRequestOptions | str,
    open_enum_validator(SecurityGroupReferencingSupportModifyTransitGatewayVpcAttachmentRequestOptions),
]
