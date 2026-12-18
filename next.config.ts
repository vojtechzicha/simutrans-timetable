import type { NextConfig } from "next";
import catalog from "./data/catalog.json";

// Sheets retired from the site (catalog status "retired": their cards moved to a per-kraj page, 18 Dec 2026) keep their old
// address: /sheet/<old slug> goes to the page that replaced it (the kraj home page when there is none). Slugs as tools/sync.mjs makes them.
const slugify = (name: string) =>
  name.replace(/\.html$/i, "").normalize("NFD").replace(/[\u0300-\u036f]/g, "").toLowerCase().replace(/[^a-z0-9]+/g, "-").replace(/^-|-$/g, "");
type Entry = { file: string; slug?: string; status?: string; supersededBy?: string | null };
const retired = (catalog as { sheets: Entry[] }).sheets.filter((c) => c.status === "retired");

const nextConfig: NextConfig = {
  cacheComponents: true,
  partialPrefetching: true,
  redirects() {
    return retired.map((c) => ({
      source: `/sheet/${c.slug ?? slugify(c.file)}`,
      destination: c.supersededBy ? `/sheet/${c.supersededBy}` : "/",
      permanent: false,
    }));
  },
};

export default nextConfig;
