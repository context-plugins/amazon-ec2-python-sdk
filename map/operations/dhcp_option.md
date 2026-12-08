<!-- Generated file — do not edit; regenerated with the SDK. -->

# DhcpOption — operations

Accessor: `client.dhcp_option` · Source: `amazon_ec2/apis/dhcp_option.py` · 4 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.dhcp_option.associate_dhcp_options

- **Route**: `POST /?Action=AssociateDhcpOptions`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def associate_dhcp_options(body: ActionAssociateDhcpOptionsRequest | ActionAssociateDhcpOptionsRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ActionAssociateDhcpOptionsRequest` | `amazon_ec2/models/action_associate_dhcp_options_request.py` |
| `ActionAssociateDhcpOptionsRequestDict` | `amazon_ec2/models/action_associate_dhcp_options_request.py` |

### client.dhcp_option.create_dhcp_options

- **Route**: `POST /?Action=CreateDhcpOptions`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def create_dhcp_options(body: ActionCreateDhcpOptionsRequest | ActionCreateDhcpOptionsRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ActionCreateDhcpOptionsRequest` | `amazon_ec2/models/action_create_dhcp_options_request.py` |
| `ActionCreateDhcpOptionsRequestDict` | `amazon_ec2/models/action_create_dhcp_options_request.py` |

### client.dhcp_option.delete_dhcp_options

- **Route**: `POST /?Action=DeleteDhcpOptions`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def delete_dhcp_options(body: ActionDeleteDhcpOptionsRequest | ActionDeleteDhcpOptionsRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ActionDeleteDhcpOptionsRequest` | `amazon_ec2/models/action_delete_dhcp_options_request.py` |
| `ActionDeleteDhcpOptionsRequestDict` | `amazon_ec2/models/action_delete_dhcp_options_request.py` |

### client.dhcp_option.describe_dhcp_options

- **Route**: `POST /?Action=DescribeDhcpOptions`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def describe_dhcp_options(body: ActionDescribeDhcpOptionsRequest | ActionDescribeDhcpOptionsRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ActionDescribeDhcpOptionsRequest` | `amazon_ec2/models/action_describe_dhcp_options_request.py` |
| `ActionDescribeDhcpOptionsRequestDict` | `amazon_ec2/models/action_describe_dhcp_options_request.py` |

