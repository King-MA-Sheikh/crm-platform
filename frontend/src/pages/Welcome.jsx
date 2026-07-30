import { useEffect } from "react";
import { Navigate } from "react-router-dom";

import { useSchema } from "../schema/SchemaContext.jsx";

export default function Welcome() {
  const { products, loading } = useSchema();

  useEffect(() => {
    document.title = "Nexus — Internal Operations Console";
  }, []);

  if (loading) {
    return <p className="text-graphite-500">Loading your workspaces…</p>;
  }

  const firstProduct = products[0];
  const firstEntity = firstProduct?.entities[0];

  if (firstProduct && firstEntity) {
    return <Navigate to={`/${firstProduct.slug}/${firstEntity.slug}`} replace />;
  }

  return (
    <div className="rounded-lg border border-dashed border-graphite-200 bg-white px-6 py-12 text-center">
      <p className="font-display text-lg font-semibold text-graphite-900">No workspaces yet</p>
      <p className="mt-1 text-sm text-graphite-500">
        Your account isn't authorized for any product yet. Contact your administrator to request access.
      </p>
    </div>
  );
}
