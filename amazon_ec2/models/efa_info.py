from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class EfaInfo(SdkBaseModel):
    maximum_efa_interfaces: Optional[int] = Field(default=UNSET, alias="MaximumEfaInterfaces")
    """The maximum number of Elastic Fabric Adapters for the instance type."""


class EfaInfoDict(TypedDict):
    maximum_efa_interfaces: NotRequired[int]
