from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .verified_access_instance_logging_configuration import (
    VerifiedAccessInstanceLoggingConfiguration,
    VerifiedAccessInstanceLoggingConfigurationDict,
)


class DescribeVerifiedAccessInstanceLoggingConfigurationsResult(SdkBaseModel):
    logging_configurations: Optional[list[VerifiedAccessInstanceLoggingConfiguration]] = Field(
        default=UNSET, alias="LoggingConfigurations"
    )
    """The logging configuration for the Verified Access instances."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """The token to use to retrieve the next page of results. This value is null when there are no more results to
    return."""


class DescribeVerifiedAccessInstanceLoggingConfigurationsResultDict(TypedDict):
    logging_configurations: NotRequired[list[VerifiedAccessInstanceLoggingConfigurationDict]]
    next_token: NotRequired[str]
