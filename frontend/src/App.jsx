import { Route, Routes } from "react-router-dom";

import { useAuth } from "./auth/AuthContext.jsx";
import Layout from "./components/Layout.jsx";
import EntityPage from "./pages/EntityPage.jsx";
import SessionScreen from "./pages/SessionScreen.jsx";
import Welcome from "./pages/Welcome.jsx";
import { SchemaProvider } from "./schema/SchemaContext.jsx";

function Splash() {
  return (
    <div className="flex h-screen items-center justify-center bg-graphite-950">
      <p className="font-display text-sm text-graphite-400">Loading Nexus…</p>
    </div>
  );
}

export default function App() {
  const { status } = useAuth();

  if (status === "loading") return <Splash />;
  if (status === "unauthenticated") return <SessionScreen />;

  return (
    <SchemaProvider>
      <Routes>
        <Route element={<Layout />}>
          <Route path="/" element={<Welcome />} />
          <Route path="/:productSlug/:entitySlug" element={<EntityPage />} />
        </Route>
      </Routes>
    </SchemaProvider>
  );
}
