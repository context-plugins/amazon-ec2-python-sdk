<!-- Generated file — do not edit; regenerated with the SDK. -->

# TransitGatewayClientVpnAttachmentApi — operations

Accessor: `client.transit_gateway_client_vpn_attachment_api` · Source: `amazon_ec2/apis/transit_gateway_client_vpn_attachment_api.py` · 3 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.transit_gateway_client_vpn_attachment_api.accept_transit_gateway_client_vpn_attachment

- **Route**: `POST /?Action=AcceptTransitGatewayClientVpnAttachment`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def accept_transit_gateway_client_vpn_attachment(body: ActionAcceptTransitGatewayClientVpnAttachmentRequest | ActionAcceptTransitGatewayClientVpnAttachmentRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ActionAcceptTransitGatewayClientVpnAttachmentRequest` | `amazon_ec2/models/action_accept_transit_gateway_client_vpn_attachment_request.py` |
| `ActionAcceptTransitGatewayClientVpnAttachmentRequestDict` | `amazon_ec2/models/action_accept_transit_gateway_client_vpn_attachment_request.py` |

### client.transit_gateway_client_vpn_attachment_api.delete_transit_gateway_client_vpn_attachment

- **Route**: `POST /?Action=DeleteTransitGatewayClientVpnAttachment`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def delete_transit_gateway_client_vpn_attachment(body: ActionDeleteTransitGatewayClientVpnAttachmentRequest | ActionDeleteTransitGatewayClientVpnAttachmentRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ActionDeleteTransitGatewayClientVpnAttachmentRequest` | `amazon_ec2/models/action_delete_transit_gateway_client_vpn_attachment_request.py` |
| `ActionDeleteTransitGatewayClientVpnAttachmentRequestDict` | `amazon_ec2/models/action_delete_transit_gateway_client_vpn_attachment_request.py` |

### client.transit_gateway_client_vpn_attachment_api.reject_transit_gateway_client_vpn_attachment

- **Route**: `POST /?Action=RejectTransitGatewayClientVpnAttachment`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def reject_transit_gateway_client_vpn_attachment(body: ActionRejectTransitGatewayClientVpnAttachmentRequest | ActionRejectTransitGatewayClientVpnAttachmentRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ActionRejectTransitGatewayClientVpnAttachmentRequest` | `amazon_ec2/models/action_reject_transit_gateway_client_vpn_attachment_request.py` |
| `ActionRejectTransitGatewayClientVpnAttachmentRequestDict` | `amazon_ec2/models/action_reject_transit_gateway_client_vpn_attachment_request.py` |

