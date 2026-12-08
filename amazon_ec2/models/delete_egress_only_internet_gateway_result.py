from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class DeleteEgressOnlyInternetGatewayResult(SdkBaseModel):
    return_code: Optional[bool] = Field(default=UNSET, alias="ReturnCode")
    """Returns true if the request succeeds; otherwise, it returns an error."""


class DeleteEgressOnlyInternetGatewayResultDict(TypedDict):
    return_code: NotRequired[bool]
