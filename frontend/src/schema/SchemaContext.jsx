import { createContext, useContext, useEffect, useState } from "react";

import client from "../api/client.js";
import { useAuth } from "../auth/AuthContext.jsx";

const SchemaContext = createContext(null);

export function SchemaProvider({ children }) {
  const { status } = useAuth();
  const [products, setProducts] = useState([]);
  const [loading, setLoading] = useState(true);

  useEffect(() => {
    if (status !== "authenticated") return;
    client
      .get("/schema/")
      .then(({ data }) => setProducts(data.products))
      .finally(() => setLoading(false));
  }, [status]);

  function findEntity(productSlug, entitySlug) {
    const product = products.find((p) => p.slug === productSlug);
    const entity = product?.entities.find((e) => e.slug === entitySlug);
    return { product, entity };
  }

  return (
    <SchemaContext.Provider value={{ products, loading, findEntity }}>
      {children}
    </SchemaContext.Provider>
  );
}

export function useSchema() {
  const ctx = useContext(SchemaContext);
  if (!ctx) throw new Error("useSchema must be used within SchemaProvider");
  return ctx;
}
