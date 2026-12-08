<!-- Generated file — do not edit; regenerated with the SDK. -->

# CapacityManagerDataExport — operations

Accessor: `client.capacity_manager_data_export` · Source: `amazon_ec2/apis/capacity_manager_data_export.py` · 3 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.capacity_manager_data_export.create_capacity_manager_data_export

- **Route**: `POST /?Action=CreateCapacityManagerDataExport`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def create_capacity_manager_data_export(body: ActionCreateCapacityManagerDataExportRequest | ActionCreateCapacityManagerDataExportRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ActionCreateCapacityManagerDataExportRequest` | `amazon_ec2/models/action_create_capacity_manager_data_export_request.py` |
| `ActionCreateCapacityManagerDataExportRequestDict` | `amazon_ec2/models/action_create_capacity_manager_data_export_request.py` |

### client.capacity_manager_data_export.delete_capacity_manager_data_export

- **Route**: `POST /?Action=DeleteCapacityManagerDataExport`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def delete_capacity_manager_data_export(body: ActionDeleteCapacityManagerDataExportRequest | ActionDeleteCapacityManagerDataExportRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ActionDeleteCapacityManagerDataExportRequest` | `amazon_ec2/models/action_delete_capacity_manager_data_export_request.py` |
| `ActionDeleteCapacityManagerDataExportRequestDict` | `amazon_ec2/models/action_delete_capacity_manager_data_export_request.py` |

### client.capacity_manager_data_export.describe_capacity_manager_data_exports

- **Route**: `POST /?Action=DescribeCapacityManagerDataExports`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def describe_capacity_manager_data_exports(body: ActionDescribeCapacityManagerDataExportsRequest | ActionDescribeCapacityManagerDataExportsRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ActionDescribeCapacityManagerDataExportsRequest` | `amazon_ec2/models/action_describe_capacity_manager_data_exports_request.py` |
| `ActionDescribeCapacityManagerDataExportsRequestDict` | `amazon_ec2/models/action_describe_capacity_manager_data_exports_request.py` |

