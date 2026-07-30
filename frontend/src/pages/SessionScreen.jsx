export default function SessionScreen() {
  return (
    <div className="flex h-screen items-center justify-center bg-graphite-950 px-6">
      <div className="max-w-sm text-center">
        <p className="font-display text-xl font-semibold text-white">Session not found</p>
        <p className="mt-2 text-sm text-graphite-400">
          Nexus doesn't have its own sign-in page — it relies on the company portal to authenticate you. Return
          to the portal and open the CRM link again from there.
        </p>
      </div>
    </div>
  );
}
