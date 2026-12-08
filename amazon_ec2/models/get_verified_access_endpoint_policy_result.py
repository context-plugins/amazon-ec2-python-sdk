from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class GetVerifiedAccessEndpointPolicyResult(SdkBaseModel):
    policy_enabled: Optional[bool] = Field(default=UNSET, alias="PolicyEnabled")
    """The status of the Verified Access policy."""

    policy_document: Optional[str] = Field(default=UNSET, alias="PolicyDocument")
    """The Verified Access policy document."""


class GetVerifiedAccessEndpointPolicyResultDict(TypedDict):
    policy_enabled: NotRequired[bool]
    policy_document: NotRequired[str]
