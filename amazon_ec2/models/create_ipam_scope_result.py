from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .ipam_scope import IpamScope, IpamScopeDict


class CreateIpamScopeResult(SdkBaseModel):
    ipam_scope: Optional[IpamScope] = Field(default=UNSET, alias="IpamScope")


class CreateIpamScopeResultDict(TypedDict):
    ipam_scope: NotRequired[IpamScopeDict]
