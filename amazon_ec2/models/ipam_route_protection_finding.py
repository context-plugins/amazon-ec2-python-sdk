from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .enums.advertisement_type_ipam_route_protection_finding import AdvertisementTypeIpamRouteProtectionFindingOrStr
from .enums.rpki_status import RpkiStatusOrStr
from .enums.rpki_strength import RpkiStrengthOrStr
from .enums.state_advertised import StateAdvertisedOrStr
from .ipam_route_origin_authorization import IpamRouteOriginAuthorization, IpamRouteOriginAuthorizationDict
from .ipam_route_overlap import IpamRouteOverlap, IpamRouteOverlapDict


class IpamRouteProtectionFinding(SdkBaseModel):
    resource_owner_id: Optional[str] = Field(default=UNSET, alias="ResourceOwnerId")
    """The ID of the resource owner."""

    resource_region: Optional[str] = Field(default=UNSET, alias="ResourceRegion")
    """The Amazon Web Services Region of the resource."""

    ipam_pool_id: Optional[str] = Field(default=UNSET, alias="IpamPoolId")
    """The ID of the IPAM pool associated with the finding."""

    cidr: Optional[str] = Field(default=UNSET, alias="Cidr")
    """The IP address prefix in CIDR notation."""

    state: Optional[StateAdvertisedOrStr] = Field(default=UNSET, alias="State")
    """The state of the BYOIP CIDR. Possible values: advertised - The CIDR is being advertised. deprovisioned - The CIDR
    has been deprovisioned. failed-deprovision - Deprovisioning failed. failed-provision - Provisioning failed.
    pending-deprovision - Deprovisioning is in progress. pending-provision - Provisioning is in progress. provisioned -
    The CIDR is provisioned. provisioned-not-publicly-advertisable - The CIDR is provisioned but not publicly
    advertisable."""

    advertisement_type: Optional[AdvertisementTypeIpamRouteProtectionFindingOrStr] = Field(
        default=UNSET, alias="AdvertisementType"
    )
    """The advertisement type. Possible values: regional - The IP address is advertised from a single location (regional
    services such as Amazon EC2). global - The IP address is advertised from multiple global locations simultaneously
    (global services such as Amazon CloudFront)."""

    network_border_group: Optional[str] = Field(default=UNSET, alias="NetworkBorderGroup")
    """The network border group."""

    pool_id: Optional[str] = Field(default=UNSET, alias="PoolId")
    """The ID of the BYOIP pool."""

    asn: Optional[str] = Field(default=UNSET, alias="Asn")
    """The Autonomous System Number (ASN) that originates the route."""

    rpki_status: Optional[RpkiStatusOrStr] = Field(default=UNSET, alias="RpkiStatus")
    """The RPKI validation status of the route. Possible values: valid - The route has a matching ROA that covers the
    prefix and origin ASN. invalid - The route has a ROA for the prefix, but the origin ASN or prefix length does not
    match. unknown - No ROA exists for the prefix, so RPKI validation cannot be performed."""

    rpki_strength: Optional[RpkiStrengthOrStr] = Field(default=UNSET, alias="RpkiStrength")
    """The RPKI enforcement strength for the route. Possible values: strict - Invalid routes are rejected. permissive -
    Invalid routes are accepted but flagged."""

    roas: Optional[list[IpamRouteOriginAuthorization]] = Field(default=UNSET, alias="Roas")
    """The Route Origin Authorizations (ROAs) that cover the prefix."""

    route_overlaps: Optional[list[IpamRouteOverlap]] = Field(default=UNSET, alias="RouteOverlaps")
    """The overlapping routes detected for this prefix."""

    sample_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="SampleTime")
    """The time when the route was last sampled."""

    roa_sample_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="RoaSampleTime")
    """The time when the ROA data was last sampled."""


class IpamRouteProtectionFindingDict(TypedDict):
    resource_owner_id: NotRequired[str]
    resource_region: NotRequired[str]
    ipam_pool_id: NotRequired[str]
    cidr: NotRequired[str]
    state: NotRequired[StateAdvertisedOrStr]
    advertisement_type: NotRequired[AdvertisementTypeIpamRouteProtectionFindingOrStr]
    network_border_group: NotRequired[str]
    pool_id: NotRequired[str]
    asn: NotRequired[str]
    rpki_status: NotRequired[RpkiStatusOrStr]
    rpki_strength: NotRequired[RpkiStrengthOrStr]
    roas: NotRequired[list[IpamRouteOriginAuthorizationDict]]
    route_overlaps: NotRequired[list[IpamRouteOverlapDict]]
    sample_time: NotRequired[RFC3339DateTime]
    roa_sample_time: NotRequired[RFC3339DateTime]
