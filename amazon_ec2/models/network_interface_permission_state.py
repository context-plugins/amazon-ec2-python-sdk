from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.state_amazon_elastic_compute_cloud_network_interface_permission_api import (
    StateAmazonElasticComputeCloudNetworkInterfacePermissionApiOrStr,
)


class NetworkInterfacePermissionState(SdkBaseModel):
    state: Optional[StateAmazonElasticComputeCloudNetworkInterfacePermissionApiOrStr] = Field(
        default=UNSET, alias="State"
    )
    """The state of the permission."""

    status_message: Optional[str] = Field(default=UNSET, alias="StatusMessage")
    """A status message, if applicable."""


class NetworkInterfacePermissionStateDict(TypedDict):
    state: NotRequired[StateAmazonElasticComputeCloudNetworkInterfacePermissionApiOrStr]
    status_message: NotRequired[str]
