from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ModifyVpcEndpointServicePayerResponsibilityResult(SdkBaseModel):
    return_value: Optional[bool] = Field(default=UNSET, alias="ReturnValue")
    """Returns true if the request succeeds; otherwise, it returns an error."""


class ModifyVpcEndpointServicePayerResponsibilityResultDict(TypedDict):
    return_value: NotRequired[bool]
