from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.state_associate_security_group_vpc_result import StateAssociateSecurityGroupVpcResultOrStr


class AssociateSecurityGroupVpcResult(SdkBaseModel):
    state: Optional[StateAssociateSecurityGroupVpcResultOrStr] = Field(default=UNSET, alias="State")
    """The state of the association."""


class AssociateSecurityGroupVpcResultDict(TypedDict):
    state: NotRequired[StateAssociateSecurityGroupVpcResultOrStr]
