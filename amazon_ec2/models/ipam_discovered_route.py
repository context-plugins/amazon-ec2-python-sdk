from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .enums.advertisement_type import AdvertisementTypeOrStr
from .enums.state_advertised import StateAdvertisedOrStr


class IpamDiscoveredRoute(SdkBaseModel):
    ipam_resource_discovery_id: Optional[str] = Field(default=UNSET, alias="IpamResourceDiscoveryId")
    """The ID of the IPAM resource discovery that discovered the route."""

    resource_region: Optional[str] = Field(default=UNSET, alias="ResourceRegion")
    """The Amazon Web Services Region where the route was discovered."""

    resource_owner_id: Optional[str] = Field(default=UNSET, alias="ResourceOwnerId")
    """The ID of the resource owner."""

    cidr: Optional[str] = Field(default=UNSET, alias="Cidr")
    """The IP address prefix of the discovered route in CIDR notation."""

    asn: Optional[str] = Field(default=UNSET, alias="Asn")
    """The Autonomous System Number (ASN) that originates the route."""

    state: Optional[StateAdvertisedOrStr] = Field(default=UNSET, alias="State")
    """The state of the BYOIP CIDR. Possible values: advertised - The CIDR is being advertised. deprovisioned - The CIDR
    has been deprovisioned. failed-deprovision - Deprovisioning failed. failed-provision - Provisioning failed.
    pending-deprovision - Deprovisioning is in progress. pending-provision - Provisioning is in progress. provisioned -
    The CIDR is provisioned. provisioned-not-publicly-advertisable - The CIDR is provisioned but not publicly
    advertisable."""

    advertisement_type: Optional[AdvertisementTypeOrStr] = Field(default=UNSET, alias="AdvertisementType")
    """The advertisement type of the route. Possible values: regional - The IP address is advertised from a single
    location (regional services such as Amazon EC2). global - The IP address is advertised from multiple global
    locations simultaneously (global services such as Amazon CloudFront)."""

    network_border_group: Optional[str] = Field(default=UNSET, alias="NetworkBorderGroup")
    """The network border group for the route."""

    pool_id: Optional[str] = Field(default=UNSET, alias="PoolId")
    """The ID of the BYOIP pool associated with the route."""

    ipam_pool_id: Optional[str] = Field(default=UNSET, alias="IpamPoolId")
    """The ID of the IPAM pool associated with the route."""

    sample_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="SampleTime")
    """The time when the route was last sampled."""


class IpamDiscoveredRouteDict(TypedDict):
    ipam_resource_discovery_id: NotRequired[str]
    resource_region: NotRequired[str]
    resource_owner_id: NotRequired[str]
    cidr: NotRequired[str]
    asn: NotRequired[str]
    state: NotRequired[StateAdvertisedOrStr]
    advertisement_type: NotRequired[AdvertisementTypeOrStr]
    network_border_group: NotRequired[str]
    pool_id: NotRequired[str]
    ipam_pool_id: NotRequired[str]
    sample_time: NotRequired[RFC3339DateTime]
