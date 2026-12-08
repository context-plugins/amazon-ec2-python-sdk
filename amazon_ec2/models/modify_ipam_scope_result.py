from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .ipam_scope import IpamScope, IpamScopeDict


class ModifyIpamScopeResult(SdkBaseModel):
    ipam_scope: Optional[IpamScope] = Field(default=UNSET, alias="IpamScope")


class ModifyIpamScopeResultDict(TypedDict):
    ipam_scope: NotRequired[IpamScopeDict]
