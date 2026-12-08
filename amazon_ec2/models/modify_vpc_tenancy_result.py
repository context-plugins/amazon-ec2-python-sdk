from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ModifyVpcTenancyResult(SdkBaseModel):
    return_value: Optional[bool] = Field(default=UNSET, alias="ReturnValue")
    """Returns true if the request succeeds; otherwise, returns an error."""


class ModifyVpcTenancyResultDict(TypedDict):
    return_value: NotRequired[bool]
