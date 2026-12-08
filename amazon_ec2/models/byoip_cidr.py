from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .asn_association_amazon_elastic_compute_cloud_operations_api import (
    AsnAssociationAmazonElasticComputeCloudOperationsApi,
    AsnAssociationAmazonElasticComputeCloudOperationsApiDict,
)
from .enums.state_byoip_cidr import StateByoipCidrOrStr


class ByoipCidr(SdkBaseModel):
    cidr: Optional[str] = Field(default=UNSET, alias="Cidr")
    """The address range, in CIDR notation."""

    description: Optional[str] = Field(default=UNSET, alias="Description")
    """The description of the address range."""

    asn_associations: Optional[list[AsnAssociationAmazonElasticComputeCloudOperationsApi]] = Field(
        default=UNSET, alias="AsnAssociations"
    )
    """The BYOIP CIDR associations with ASNs."""

    status_message: Optional[str] = Field(default=UNSET, alias="StatusMessage")
    """Upon success, contains the ID of the address pool. Otherwise, contains an error message."""

    state: Optional[StateByoipCidrOrStr] = Field(default=UNSET, alias="State")
    """The state of the address range. advertised: The address range is being advertised to the internet by Amazon Web
    Services. deprovisioned: The address range is deprovisioned. failed-deprovision: The request to deprovision the
    address range was unsuccessful. Ensure that all EIPs from the range have been deallocated and try again.
    failed-provision: The request to provision the address range was unsuccessful. pending-deprovision: You’ve submitted
    a request to deprovision an address range and it's pending. pending-provision: You’ve submitted a request to
    provision an address range and it's pending."""

    network_border_group: Optional[str] = Field(default=UNSET, alias="NetworkBorderGroup")
    """If you have Local Zones enabled, you can choose a network border group for Local Zones when you provision and
    advertise a BYOIPv4 CIDR. Choose the network border group carefully as the EIP and the Amazon Web Services resource
    it is associated with must reside in the same network border group. You can provision BYOIP address ranges to and
    advertise them in the following Local Zone network border groups: us-east-1-dfw-2 us-west-2-lax-1 us-west-2-phx-2
    You cannot provision or advertise BYOIPv6 address ranges in Local Zones at this time."""

    advertisement_type: Optional[str] = Field(default=UNSET, alias="AdvertisementType")
    """Specifies the advertisement method for the BYOIP CIDR. Valid values are: unicast: IP is advertised from a single
    location (regional services like EC2) anycast: IP is advertised from multiple global locations simultaneously
    (global services like CloudFront) For more information, see Bring your own IP to CloudFront using IPAM in the Amazon
    VPC IPAM User Guide."""

    pool_id: Optional[str] = Field(default=UNSET, alias="PoolId")
    """The ID of the address pool associated with the CIDR."""

    ipam_pool_id: Optional[str] = Field(default=UNSET, alias="IpamPoolId")
    """The ID of the IPAM pool associated with the CIDR."""


class ByoipCidrDict(TypedDict):
    cidr: NotRequired[str]
    description: NotRequired[str]
    asn_associations: NotRequired[list[AsnAssociationAmazonElasticComputeCloudOperationsApiDict]]
    status_message: NotRequired[str]
    state: NotRequired[StateByoipCidrOrStr]
    network_border_group: NotRequired[str]
    advertisement_type: NotRequired[str]
    pool_id: NotRequired[str]
    ipam_pool_id: NotRequired[str]
