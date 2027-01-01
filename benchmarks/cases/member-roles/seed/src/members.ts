import { can, type Role } from "./permissions";
import type { Store } from "./store";

export class AccessError extends Error {}

export type RoleChange = { target: string; role: Role };

export function changeRole(store: Store, workspace: string, actor: string, target: string, role: Role): void {
  const members = store.members(workspace);
  if (!can(members.get(actor), "changeRole")) throw new AccessError(`${actor} cannot change roles`);
  const from = members.get(target);
  if (!from) throw new Error(`${target} is not a member`);
  members.set(target, role);
  store.audit.push({ workspace, actor, target, from, to: role });
}

export function changeRoles(store: Store, workspace: string, actor: string, changes: RoleChange[]): void {
  const members = store.members(workspace);
  if (!can(members.get(actor), "changeRole")) throw new AccessError(`${actor} cannot change roles`);
  for (const { target, role } of changes) {
    const from = members.get(target);
    if (!from) throw new Error(`${target} is not a member`);
    members.set(target, role);
    store.audit.push({ workspace, actor, target, from, to: role });
  }
}
