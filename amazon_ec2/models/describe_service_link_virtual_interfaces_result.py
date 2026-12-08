from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .service_link_virtual_interface import ServiceLinkVirtualInterface, ServiceLinkVirtualInterfaceDict


class DescribeServiceLinkVirtualInterfacesResult(SdkBaseModel):
    service_link_virtual_interfaces: Optional[list[ServiceLinkVirtualInterface]] = Field(
        default=UNSET, alias="ServiceLinkVirtualInterfaces"
    )
    """Describes the service link virtual interfaces."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """The token to use to retrieve the next page of results. This value is null when there are no more results to
    return."""


class DescribeServiceLinkVirtualInterfacesResultDict(TypedDict):
    service_link_virtual_interfaces: NotRequired[list[ServiceLinkVirtualInterfaceDict]]
    next_token: NotRequired[str]
