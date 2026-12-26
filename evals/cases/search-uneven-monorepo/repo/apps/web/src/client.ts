import { legacyFetch } from "@acme/http";

export const load = () => legacyFetch("/api/items");
