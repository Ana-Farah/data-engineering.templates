# Create Mask Policies

The script `create_mask_policies.py` copies masking policies to security zones. The copy can be from Security Zone to Security Zone, or Global to Security Zone.

Depending on the scenario in which the policies need to be copied, some changes need to be made to the script.


## Important points
In the `auth` variable, change to your network username and password, to authentica to [Ranger](https://ranger-trino.de.in.devneon.com.br/).

```
auth = ('u00XXXX', 'XXXXX')
```

If the policies that need to be copied are in a security zone, you will need to uncomment the `zoneName` parameter in the `params` variable, so that the code only returns policies from that specific security zone.

```
, "zoneName": "<zone_name>"
```

Otherwise, if global policies need to be copied, keep the line commented out.

```
# , "zoneName": "<zone_name>"
```

To return only policies with a certain prefix in the name, change the value to in the block below.

```
masking_policies = [policy for policy in all_policies
                    if '<policy_prefix>' in policy.get('name', '').lower()]
```

Another point that needs attention is the construction of the new political name. <br />
For example:
If the policy has to undergo this transformation
- From: `databasecore.public.user.full_name`
- To: `trusted_zone.databasecore.public_user.full_name`

Use the code block below:
```
catalog = 'trusted_zone'
schema = 'trusted_' + policy_name[0].lower()
table = policy_name[1].lower() + '_' + policy_name[2].lower()
column = policy_name[3].lower()
```

If the policy has to undergo this transformation
- From: `trusted.neonpottencial.dbo_clientregister.name`
- To: `neonpottencial.dbo.cliente_register.name`

Use the code block below:
```
catalog = policy_name[1].lower()
schema, table = policy_name[2].lower().split('_', 1)
column = policy_name[3].lower()
```

If the policy has to undergo this transformation
- From: `trusted.biorc_sfinance_em.em32.em32_nm_email`
- To: `sfinance_em.dbo.em32.em32_nm_email`

Use the code block below:
```
catalog = policy_name[1].lower().split('_',1)[-1]
schema = 'dbo'
table = policy_name[2].lower()
column = policy_name[3].lower()
```

> If other cases occur in this step, update the README with the new example(s).

If you need to add a new unmasking condition to the policy, uncomment the unmask_condition variable and change the following values:
- type: Permissions in the specific field
- users: Users who will have permission (separated by comma)
- roles: Roles that will have permission (separated by comma)
```
unmask_condition = {"accesses": [{"type": "select", "isAllowed": True}], "users": [], "groups": [], "roles": [], "conditions": [], "delegateAdmin": False, "dataMaskInfo": "dataMaskType": "MASK_NONE", "valueExpr": ""}}
```

When using de unmask condition, uncomment the line below, to be used in the target_policy.
```
target_policy['dataMaskPolicyItems'].insert(0,unmask_condition)
```

After these changes, just run the script and it will copy the policies to the new zone.


## Apache Ranger lib (apache_ranger)

Lib that can be used to perform some actions with the Ranger API.
