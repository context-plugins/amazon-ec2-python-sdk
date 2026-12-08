from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.http_endpoint import HttpEndpointOrStr
from .enums.http_tokens import HttpTokensOrStr


class FleetInstanceMetadataOptionsRequest(SdkBaseModel):
    http_tokens: Optional[HttpTokensOrStr] = Field(default=UNSET, alias="HttpTokens")
    """Indicates whether IMDSv2 is required. optional - IMDSv2 is optional, which means that you can use either IMDSv2
    or IMDSv1. required - IMDSv2 is required, which means that IMDSv1 is disabled, and you must use IMDSv2."""

    http_put_response_hop_limit: Optional[int] = Field(default=UNSET, alias="HttpPutResponseHopLimit")
    """The desired HTTP PUT response hop limit for instance metadata requests. The larger the number, the further
    instance metadata requests can travel. Default: 1 Possible values: Integers from 1 to 64"""

    http_endpoint: Optional[HttpEndpointOrStr] = Field(default=UNSET, alias="HttpEndpoint")
    """Enables or disables the HTTP metadata endpoint on your instances. enabled - The HTTP metadata endpoint is
    enabled. disabled - The HTTP metadata endpoint is disabled."""


class FleetInstanceMetadataOptionsRequestDict(TypedDict):
    http_tokens: NotRequired[HttpTokensOrStr]
    http_put_response_hop_limit: NotRequired[int]
    http_endpoint: NotRequired[HttpEndpointOrStr]
