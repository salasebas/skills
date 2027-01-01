import { can, type Role } from "./permissions";
import type { AuditEntry, Store } from "./store";

export class AccessError extends Error {}

export type RoleChange = { target: string; role: Role };

export function changeRole(store: Store, workspace: string, actor: string, target: string, role: Role): void {
  changeRoles(store, workspace, actor, [{ target, role }]);
}

export function changeRoles(store: Store, workspace: string, actor: string, changes: RoleChange[]): void {
  const members = store.members(workspace);
  const actorRole = members.get(actor);
  if (!can(actorRole, "changeRole")) throw new AccessError(`${actor} cannot change roles`);
  const next = new Map(members);
  const audit: AuditEntry[] = [];
  for (const { target, role } of changes) {
    const from = next.get(target);
    if (!from) throw new Error(`${target} is not a member`);
    if (actorRole !== "owner" && (from === "owner" || role === "owner"))
      throw new AccessError(`${actor} cannot manage owners`);
    if (from === role) continue;
    next.set(target, role);
    audit.push({ workspace, actor, target, from, to: role });
  }
  if (![...next.values()].includes("owner")) throw new AccessError("A workspace needs an owner");
  for (const { target } of audit) members.set(target, next.get(target)!);
  store.audit.push(...audit);
}
