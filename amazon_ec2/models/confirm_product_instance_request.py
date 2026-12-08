from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ConfirmProductInstanceRequest(SdkBaseModel):
    instance_id: str = Field(alias="InstanceId")
    """The ID of the instance."""

    product_code: str = Field(alias="ProductCode")
    """The product code. This must be a product code that you own."""

    dry_run: Optional[bool] = Field(default=UNSET, alias="DryRun")
    """Checks whether you have the required permissions for the operation, without actually making the request, and
    provides an error response. If you have the required permissions, the error response is DryRunOperation. Otherwise,
    it is UnauthorizedOperation."""


class ConfirmProductInstanceRequestDict(TypedDict):
    instance_id: str
    product_code: str
    dry_run: NotRequired[bool]
