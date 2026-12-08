<!-- Generated file — do not edit; regenerated with the SDK. -->

# TransitGatewayMulticastDomainAssociationApi — operations

Accessor: `client.transit_gateway_multicast_domain_association_api` · Source: `amazon_ec2/apis/transit_gateway_multicast_domain_association_api.py` · 3 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.transit_gateway_multicast_domain_association_api.accept_transit_gateway_multicast_domain_associations

- **Route**: `POST /?Action=AcceptTransitGatewayMulticastDomainAssociations`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def accept_transit_gateway_multicast_domain_associations(body: ActionAcceptTransitGatewayMulticastDomainAssociationsRequest | ActionAcceptTransitGatewayMulticastDomainAssociationsRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ActionAcceptTransitGatewayMulticastDomainAssociationsRequest` | `amazon_ec2/models/action_accept_transit_gateway_multicast_domain_associations_request.py` |
| `ActionAcceptTransitGatewayMulticastDomainAssociationsRequestDict` | `amazon_ec2/models/action_accept_transit_gateway_multicast_domain_associations_request.py` |

### client.transit_gateway_multicast_domain_association_api.get_transit_gateway_multicast_domain_associations

- **Route**: `POST /?Action=GetTransitGatewayMulticastDomainAssociations`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def get_transit_gateway_multicast_domain_associations(body: ActionGetTransitGatewayMulticastDomainAssociationsRequest | ActionGetTransitGatewayMulticastDomainAssociationsRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ActionGetTransitGatewayMulticastDomainAssociationsRequest` | `amazon_ec2/models/action_get_transit_gateway_multicast_domain_associations_request.py` |
| `ActionGetTransitGatewayMulticastDomainAssociationsRequestDict` | `amazon_ec2/models/action_get_transit_gateway_multicast_domain_associations_request.py` |

### client.transit_gateway_multicast_domain_association_api.reject_transit_gateway_multicast_domain_associations

- **Route**: `POST /?Action=RejectTransitGatewayMulticastDomainAssociations`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def reject_transit_gateway_multicast_domain_associations(body: ActionRejectTransitGatewayMulticastDomainAssociationsRequest | ActionRejectTransitGatewayMulticastDomainAssociationsRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ActionRejectTransitGatewayMulticastDomainAssociationsRequest` | `amazon_ec2/models/action_reject_transit_gateway_multicast_domain_associations_request.py` |
| `ActionRejectTransitGatewayMulticastDomainAssociationsRequestDict` | `amazon_ec2/models/action_reject_transit_gateway_multicast_domain_associations_request.py` |

