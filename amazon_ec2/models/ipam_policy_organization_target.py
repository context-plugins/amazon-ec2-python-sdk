from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class IpamPolicyOrganizationTarget(SdkBaseModel):
    organization_target_id: Optional[str] = Field(default=UNSET, alias="OrganizationTargetId")
    """The ID of the Amazon Web Services Organizations target. A target can be an individual Amazon Web Services account
    or an entity within an Amazon Web Services Organization to which an IPAM policy can be applied."""


class IpamPolicyOrganizationTargetDict(TypedDict):
    organization_target_id: NotRequired[str]
