import { NavLink } from "react-router-dom";

import { useAuth } from "../auth/AuthContext.jsx";
import { useSchema } from "../schema/SchemaContext.jsx";

// Each product gets a fixed accent used consistently for its nav
// entry, active-state highlight, and page header — a small "workspace
// tinting" system so the shell reads as one console while each
// product still feels distinct, without a different layout per one.
const WORKSPACE_ACCENTS = {
  edupulse: { bar: "bg-workspace-edupulse", text: "text-workspace-edupulse", ring: "ring-workspace-edupulse" },
  cloudmetric: { bar: "bg-workspace-cloudmetric", text: "text-workspace-cloudmetric", ring: "ring-workspace-cloudmetric" },
};

export function accentFor(productSlug) {
  return WORKSPACE_ACCENTS[productSlug] || { bar: "bg-graphite-500", text: "text-graphite-500", ring: "ring-graphite-500" };
}

export default function Sidebar() {
  const { employee } = useAuth();
  const { products } = useSchema();

  return (
    <aside className="flex h-screen w-64 shrink-0 flex-col bg-graphite-950 text-graphite-100">
      <div className="px-5 pt-6 pb-4">
        <p className="font-display text-lg font-semibold tracking-tight text-white">Nexus</p>
        <p className="text-xs text-graphite-400">Internal Operations Console</p>
      </div>

      <nav className="flex-1 overflow-y-auto px-3 py-2">
        {products.map((product) => {
          const accent = accentFor(product.slug);
          return (
            <div key={product.slug} className="mb-5">
              <div className="mb-1 flex items-center gap-2 px-2">
                <span className={`h-1.5 w-1.5 rounded-full ${accent.bar}`} aria-hidden="true" />
                <p className="text-xs font-semibold uppercase tracking-wider text-graphite-400">
                  {product.label}
                </p>
              </div>
              <ul>
                {product.entities.map((entity) => (
                  <li key={entity.slug}>
                    <NavLink
                      to={`/${product.slug}/${entity.slug}`}
                      className={({ isActive }) =>
                        `focus-ring block rounded-md px-3 py-2 text-sm transition-colors ${
                          isActive
                            ? `bg-graphite-800 text-white ${accent.text}`
                            : "text-graphite-300 hover:bg-graphite-900 hover:text-white"
                        }`
                      }
                    >
                      {entity.pluralLabel}
                    </NavLink>
                  </li>
                ))}
              </ul>
            </div>
          );
        })}
        {products.length === 0 && (
          <p className="px-2 text-sm text-graphite-500">No products authorized for your account yet.</p>
        )}
      </nav>

      <div className="border-t border-graphite-800 px-4 py-4">
        <p className="text-sm font-medium text-white">{employee?.name}</p>
        <p className="text-xs text-graphite-400">{employee?.email}</p>
        <p className="mt-1 inline-block rounded bg-graphite-800 px-2 py-0.5 text-[11px] uppercase tracking-wide text-graphite-300">
          {employee?.role}
        </p>
      </div>
    </aside>
  );
}
