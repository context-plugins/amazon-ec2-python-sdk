from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.state_disassociate_security_group_vpc_result import StateDisassociateSecurityGroupVpcResultOrStr


class DisassociateSecurityGroupVpcResult(SdkBaseModel):
    state: Optional[StateDisassociateSecurityGroupVpcResultOrStr] = Field(default=UNSET, alias="State")
    """The state of the disassociation."""


class DisassociateSecurityGroupVpcResultDict(TypedDict):
    state: NotRequired[StateDisassociateSecurityGroupVpcResultOrStr]
