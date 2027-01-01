import { expect, test } from "bun:test";
import { AccessError, changeRole, changeRoles } from "../src/members";
import { Store } from "../src/store";

function workspace(): Store {
  const store = new Store();
  const members = store.members("acme");
  members.set("olga", "owner").set("adam", "admin").set("eve", "editor").set("vic", "viewer");
  return store;
}

test("an owner changes a role", () => {
  const store = workspace();
  changeRole(store, "acme", "olga", "vic", "editor");
  expect(store.members("acme").get("vic")).toBe("editor");
  expect(store.audit).toEqual([{ workspace: "acme", actor: "olga", target: "vic", from: "viewer", to: "editor" }]);
});

test("an editor cannot change roles", () => {
  expect(() => changeRoles(workspace(), "acme", "eve", [{ target: "vic", role: "editor" }])).toThrow(AccessError);
});
