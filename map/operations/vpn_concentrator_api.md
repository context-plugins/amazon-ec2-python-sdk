<!-- Generated file — do not edit; regenerated with the SDK. -->

# VpnConcentratorApi — operations

Accessor: `client.vpn_concentrator_api` · Source: `amazon_ec2/apis/vpn_concentrator_api.py` · 3 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.vpn_concentrator_api.create_vpn_concentrator

- **Route**: `POST /?Action=CreateVpnConcentrator`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def create_vpn_concentrator(body: ActionCreateVpnConcentratorRequest | ActionCreateVpnConcentratorRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ActionCreateVpnConcentratorRequest` | `amazon_ec2/models/action_create_vpn_concentrator_request.py` |
| `ActionCreateVpnConcentratorRequestDict` | `amazon_ec2/models/action_create_vpn_concentrator_request.py` |

### client.vpn_concentrator_api.delete_vpn_concentrator

- **Route**: `POST /?Action=DeleteVpnConcentrator`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def delete_vpn_concentrator(body: ActionDeleteVpnConcentratorRequest | ActionDeleteVpnConcentratorRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ActionDeleteVpnConcentratorRequest` | `amazon_ec2/models/action_delete_vpn_concentrator_request.py` |
| `ActionDeleteVpnConcentratorRequestDict` | `amazon_ec2/models/action_delete_vpn_concentrator_request.py` |

### client.vpn_concentrator_api.describe_vpn_concentrators

- **Route**: `POST /?Action=DescribeVpnConcentrators`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def describe_vpn_concentrators(body: ActionDescribeVpnConcentratorsRequest | ActionDescribeVpnConcentratorsRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ActionDescribeVpnConcentratorsRequest` | `amazon_ec2/models/action_describe_vpn_concentrators_request.py` |
| `ActionDescribeVpnConcentratorsRequestDict` | `amazon_ec2/models/action_describe_vpn_concentrators_request.py` |

