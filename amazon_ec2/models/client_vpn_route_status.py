from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.code_amazon_elastic_compute_cloud_client_vpn_route_api import (
    CodeAmazonElasticComputeCloudClientVpnRouteApiOrStr,
)


class ClientVpnRouteStatus(SdkBaseModel):
    code: Optional[CodeAmazonElasticComputeCloudClientVpnRouteApiOrStr] = Field(default=UNSET, alias="Code")
    """The state of the Client VPN endpoint route."""

    message: Optional[str] = Field(default=UNSET, alias="Message")
    """A message about the status of the Client VPN endpoint route, if applicable."""


class ClientVpnRouteStatusDict(TypedDict):
    code: NotRequired[CodeAmazonElasticComputeCloudClientVpnRouteApiOrStr]
    message: NotRequired[str]
