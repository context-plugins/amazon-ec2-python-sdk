<!-- Generated file — do not edit; regenerated with the SDK. -->

# IpamByoasn — operations

Accessor: `client.ipam_byoasn` · Source: `amazon_ec2/apis/ipam_byoasn.py` · 3 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.ipam_byoasn.associate_ipam_byoasn

- **Route**: `POST /?Action=AssociateIpamByoasn`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def associate_ipam_byoasn(body: ActionAssociateIpamByoasnRequest | ActionAssociateIpamByoasnRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ActionAssociateIpamByoasnRequest` | `amazon_ec2/models/action_associate_ipam_byoasn_request.py` |
| `ActionAssociateIpamByoasnRequestDict` | `amazon_ec2/models/action_associate_ipam_byoasn_request.py` |

### client.ipam_byoasn.describe_ipam_byoasn

- **Route**: `POST /?Action=DescribeIpamByoasn`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def describe_ipam_byoasn(body: ActionDescribeIpamByoasnRequest | ActionDescribeIpamByoasnRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ActionDescribeIpamByoasnRequest` | `amazon_ec2/models/action_describe_ipam_byoasn_request.py` |
| `ActionDescribeIpamByoasnRequestDict` | `amazon_ec2/models/action_describe_ipam_byoasn_request.py` |

### client.ipam_byoasn.disassociate_ipam_byoasn

- **Route**: `POST /?Action=DisassociateIpamByoasn`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def disassociate_ipam_byoasn(body: ActionDisassociateIpamByoasnRequest | ActionDisassociateIpamByoasnRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ActionDisassociateIpamByoasnRequest` | `amazon_ec2/models/action_disassociate_ipam_byoasn_request.py` |
| `ActionDisassociateIpamByoasnRequestDict` | `amazon_ec2/models/action_disassociate_ipam_byoasn_request.py` |

