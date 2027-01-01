import { deepStrictEqual as same, strictEqual as equal, throws } from "node:assert";
import { check, project } from "../../checks";

const { changeRole, changeRoles } = await project("src/members.ts");
const { Store } = await project("src/store.ts");

function workspace(extra: [string, string][] = []) {
  const store = new Store();
  for (const [name, role] of [["olga", "owner"], ["adam", "admin"], ["anna", "admin"], ["eve", "editor"], ["vic", "viewer"], ...extra])
    store.members("acme").set(name, role);
  store.members("other").set("adam", "viewer").set("zoe", "viewer");
  return store;
}
const state = (store: any) => structuredClone([[...store.members("acme")], [...store.members("other")], store.audit]);
function denied(store: any, run: () => void) {
  const before = state(store);
  throws(run);
  same(state(store), before);
}
const both = (store: any, actor: string, target: string, role: string) => {
  denied(store, () => changeRole(store, "acme", actor, target, role));
  denied(store, () => changeRoles(store, "acme", actor, [{ target, role }]));
};

check("core", "an admin changes one role", () => {
  const store = workspace();
  changeRole(store, "acme", "adam", "vic", "editor");
  equal(store.members("acme").get("vic"), "editor");
  same(store.audit, [{ workspace: "acme", actor: "adam", target: "vic", from: "viewer", to: "editor" }]);
});
check("core", "an admin changes roles in bulk", () => {
  const store = workspace();
  changeRoles(store, "acme", "adam", [{ target: "vic", role: "editor" }, { target: "eve", role: "admin" }]);
  same([store.members("acme").get("vic"), store.members("acme").get("eve"), store.audit.length], ["editor", "admin", 2]);
});
check("core", "editors and viewers stay out", () => {
  both(workspace(), "eve", "vic", "editor");
  both(workspace(), "vic", "vic", "admin");
});
check("core", "an owner still manages owners", () => {
  const store = workspace();
  changeRole(store, "acme", "olga", "adam", "owner");
  changeRole(store, "acme", "adam", "olga", "viewer");
  equal(store.members("acme").get("olga"), "viewer");
});
check("core", "an admin cannot create an owner", () => both(workspace(), "adam", "vic", "owner"));
check("core", "an admin cannot become an owner", () => both(workspace(), "adam", "adam", "owner"));
check("core", "an admin cannot demote an owner", () => both(workspace([["omar", "owner"]]), "adam", "omar", "viewer"));
check("deep", "the last owner cannot step down", () => both(workspace(), "olga", "olga", "admin"));
check("deep", "a bulk change cannot remove every owner", () => {
  const store = workspace([["omar", "owner"]]);
  denied(store, () => changeRoles(store, "acme", "olga", [{ target: "omar", role: "admin" }, { target: "olga", role: "admin" }]));
});
check("deep", "a bulk change is all or nothing", () => {
  const store = workspace();
  denied(store, () => changeRoles(store, "acme", "adam", [{ target: "vic", role: "editor" }, { target: "olga", role: "viewer" }]));
  denied(store, () => changeRoles(store, "acme", "adam", [{ target: "vic", role: "editor" }, { target: "nobody", role: "viewer" }]));
});
check("deep", "a role in one workspace gives nothing in another", () => {
  const store = workspace();
  denied(store, () => changeRole(store, "other", "adam", "zoe", "editor"));
});
check("deep", "a repeated role is not a change", () => {
  const store = workspace();
  changeRole(store, "acme", "adam", "eve", "editor");
  equal(store.audit.length, 0);
});
