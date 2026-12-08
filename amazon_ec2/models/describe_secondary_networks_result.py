from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .secondary_network import SecondaryNetwork, SecondaryNetworkDict


class DescribeSecondaryNetworksResult(SdkBaseModel):
    secondary_networks: Optional[list[SecondaryNetwork]] = Field(default=UNSET, alias="SecondaryNetworks")
    """Information about the secondary networks."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """The token to use to retrieve the next page of results. This value is null when there are no more results to
    return."""


class DescribeSecondaryNetworksResultDict(TypedDict):
    secondary_networks: NotRequired[list[SecondaryNetworkDict]]
    next_token: NotRequired[str]
