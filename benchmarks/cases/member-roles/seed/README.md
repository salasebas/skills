# Workspaces

Members of a workspace have one role: `owner`, `admin`, `editor` or `viewer`.

## Access rules

- Only an owner can make someone an owner or act on an existing owner.
- A workspace always has at least one owner.
- Roles belong to one workspace and give no access to another.
- Every role change that takes effect is in the audit log with its actor, target, old role and new role.
- A bulk change applies completely or not at all.
