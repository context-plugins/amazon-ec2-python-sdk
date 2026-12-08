from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .secondary_interface import SecondaryInterface, SecondaryInterfaceDict


class DescribeSecondaryInterfacesResult(SdkBaseModel):
    secondary_interfaces: Optional[list[SecondaryInterface]] = Field(default=UNSET, alias="SecondaryInterfaces")
    """Information about the secondary interfaces."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """The token to use to retrieve the next page of results. This value is null when there are no more results to
    return."""


class DescribeSecondaryInterfacesResultDict(TypedDict):
    secondary_interfaces: NotRequired[list[SecondaryInterfaceDict]]
    next_token: NotRequired[str]
