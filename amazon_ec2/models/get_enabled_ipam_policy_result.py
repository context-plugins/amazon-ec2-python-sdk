from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.managed_by_get_enabled_ipam_policy_result import ManagedByGetEnabledIpamPolicyResultOrStr


class GetEnabledIpamPolicyResult(SdkBaseModel):
    ipam_policy_enabled: Optional[bool] = Field(default=UNSET, alias="IpamPolicyEnabled")
    """Indicates whether the IPAM policy is enabled."""

    ipam_policy_id: Optional[str] = Field(default=UNSET, alias="IpamPolicyId")
    """The ID of the enabled IPAM policy."""

    managed_by: Optional[ManagedByGetEnabledIpamPolicyResultOrStr] = Field(default=UNSET, alias="ManagedBy")
    """The entity that manages the IPAM policy."""


class GetEnabledIpamPolicyResultDict(TypedDict):
    ipam_policy_enabled: NotRequired[bool]
    ipam_policy_id: NotRequired[str]
    managed_by: NotRequired[ManagedByGetEnabledIpamPolicyResultOrStr]
