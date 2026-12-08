from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .service_detail import ServiceDetail, ServiceDetailDict


class DescribeVpcEndpointServicesResult(SdkBaseModel):
    service_names: Optional[list[str]] = Field(default=UNSET, alias="ServiceNames")
    """The supported services."""

    service_details: Optional[list[ServiceDetail]] = Field(default=UNSET, alias="ServiceDetails")
    """Information about the service."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """The token to use when requesting the next set of items. If there are no additional items to return, the string is
    empty."""


class DescribeVpcEndpointServicesResultDict(TypedDict):
    service_names: NotRequired[list[str]]
    service_details: NotRequired[list[ServiceDetailDict]]
    next_token: NotRequired[str]
