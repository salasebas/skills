export type Role = "owner" | "admin" | "editor" | "viewer";
export type Action = "invite" | "changeRole" | "remove" | "editProject" | "viewProject";

const allowed: Record<Action, readonly Role[]> = {
  invite: ["owner", "admin"],
  changeRole: ["owner", "admin"],
  remove: ["owner"],
  editProject: ["owner", "admin", "editor"],
  viewProject: ["owner", "admin", "editor", "viewer"],
};

export function can(role: Role | undefined, action: Action): boolean {
  return role !== undefined && allowed[action].includes(role);
}
