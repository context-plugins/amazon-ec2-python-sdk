from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class UpdateSecurityGroupRuleDescriptionsIngressResult(SdkBaseModel):
    return_: Optional[bool] = Field(default=UNSET, alias="Return")
    """Returns true if the request succeeds; otherwise, returns an error."""


class UpdateSecurityGroupRuleDescriptionsIngressResultDict(TypedDict):
    return_: NotRequired[bool]
