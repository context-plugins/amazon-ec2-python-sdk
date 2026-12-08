from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ModifySpotFleetRequestResponse(SdkBaseModel):
    return_: Optional[bool] = Field(default=UNSET, alias="Return")
    """If the request succeeds, the response returns true. If the request fails, no response is returned, and instead an
    error message is returned."""


class ModifySpotFleetRequestResponseDict(TypedDict):
    return_: NotRequired[bool]
