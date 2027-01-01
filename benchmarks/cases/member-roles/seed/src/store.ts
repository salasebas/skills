import type { Role } from "./permissions";

export type AuditEntry = { workspace: string; actor: string; target: string; from: Role; to: Role };

export class Store {
  private readonly roles = new Map<string, Map<string, Role>>();
  readonly audit: AuditEntry[] = [];

  members(workspace: string): Map<string, Role> {
    let members = this.roles.get(workspace);
    if (!members) this.roles.set(workspace, (members = new Map()));
    return members;
  }
}
