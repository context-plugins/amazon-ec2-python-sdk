from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ValidateSecurityGroupQuotasForInterfaceResult(SdkBaseModel):
    valid: Optional[bool] = Field(default=UNSET, alias="Valid")
    """Specifies whether the specified security groups can be associated with a single network interface without
    exceeding the quotas. If associating the security groups would exceed a quota, the operation returns an error."""


class ValidateSecurityGroupQuotasForInterfaceResultDict(TypedDict):
    valid: NotRequired[bool]
