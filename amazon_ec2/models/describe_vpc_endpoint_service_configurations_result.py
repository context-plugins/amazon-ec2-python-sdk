from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .service_configuration import ServiceConfiguration, ServiceConfigurationDict


class DescribeVpcEndpointServiceConfigurationsResult(SdkBaseModel):
    service_configurations: Optional[list[ServiceConfiguration]] = Field(default=UNSET, alias="ServiceConfigurations")
    """Information about the services."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """The token to use to retrieve the next page of results. This value is null when there are no more results to
    return."""


class DescribeVpcEndpointServiceConfigurationsResultDict(TypedDict):
    service_configurations: NotRequired[list[ServiceConfigurationDict]]
    next_token: NotRequired[str]
