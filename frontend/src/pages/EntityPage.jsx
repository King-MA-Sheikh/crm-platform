import { useEffect, useState } from "react";
import { useParams } from "react-router-dom";

import client from "../api/client.js";
import { accentFor } from "../components/Sidebar.jsx";
import EntityForm from "../components/EntityForm.jsx";
import EntityTable from "../components/EntityTable.jsx";
import Modal from "../components/Modal.jsx";
import { useSchema } from "../schema/SchemaContext.jsx";

export default function EntityPage() {
  const { productSlug, entitySlug } = useParams();
  const { findEntity } = useSchema();
  const { product, entity } = findEntity(productSlug, entitySlug);

  const [records, setRecords] = useState([]);
  const [loading, setLoading] = useState(true);
  const [modalRecord, setModalRecord] = useState(null); // null = closed, {} = create, {...} = edit
  const [submitting, setSubmitting] = useState(false);
  const [banner, setBanner] = useState(null);

  const listUrl = `/${productSlug}/${entitySlug}/`;

  useEffect(() => {
    if (!entity) return;
    setLoading(true);
    client
      .get(listUrl)
      .then(({ data }) => setRecords(data.results ?? data))
      .finally(() => setLoading(false));
  }, [listUrl, entity]);

  if (!entity) {
    return <p className="text-graphite-500">Loading workspace…</p>;
  }

  const accent = accentFor(productSlug);

  async function handleSave(payload, setErrors) {
    setSubmitting(true);
    try {
      if (modalRecord.id) {
        const { data } = await client.patch(`${listUrl}${modalRecord.id}/`, payload);
        setRecords((prev) => prev.map((r) => (r.id === data.id ? data : r)));
      } else {
        const { data } = await client.post(listUrl, payload);
        setRecords((prev) => [data, ...prev]);
      }
      setModalRecord(null);
      setBanner({ tone: "success", message: "Saved successfully." });
    } catch (err) {
      const detail = err.response?.data?.error?.detail;
      if (detail && typeof detail === "object") {
        const fieldErrors = {};
        for (const [key, val] of Object.entries(detail)) {
          fieldErrors[key] = Array.isArray(val) ? val.join(" ") : String(val);
        }
        setErrors(fieldErrors);
      } else {
        setErrors({ __all__: err.response?.data?.error?.message || "Something went wrong." });
      }
    } finally {
      setSubmitting(false);
    }
  }

  async function handleDelete(record) {
    if (!window.confirm(`Delete this ${entity.label.toLowerCase()}? This cannot be undone.`)) return;
    await client.delete(`${listUrl}${record.id}/`);
    setRecords((prev) => prev.filter((r) => r.id !== record.id));
    setBanner({ tone: "success", message: "Deleted." });
  }

  return (
    <div>
      <div className="mb-6 flex items-center justify-between">
        <div>
          <p className={`text-xs font-semibold uppercase tracking-wide ${accent.text}`}>{product.label}</p>
          <h1 className="font-display text-2xl font-semibold text-graphite-900">{entity.pluralLabel}</h1>
        </div>
        <button
          type="button"
          onClick={() => setModalRecord({})}
          className="focus-ring rounded-md bg-graphite-950 px-4 py-2 text-sm font-medium text-white hover:bg-graphite-800"
        >
          New {entity.label}
        </button>
      </div>

      {banner && (
        <div className="mb-4 rounded-md bg-signal-success/10 px-4 py-2 text-sm text-signal-success">
          {banner.message}
        </div>
      )}

      {loading ? (
        <p className="text-sm text-graphite-400">Loading {entity.pluralLabel.toLowerCase()}…</p>
      ) : (
        <EntityTable entity={entity} records={records} onEdit={setModalRecord} onDelete={handleDelete} />
      )}

      {modalRecord !== null && (
        <Modal
          title={modalRecord.id ? `Edit ${entity.label}` : `New ${entity.label}`}
          onClose={() => setModalRecord(null)}
        >
          <EntityForm
            entity={entity}
            initialData={modalRecord}
            submitting={submitting}
            onCancel={() => setModalRecord(null)}
            onSubmit={handleSave}
          />
        </Modal>
      )}
    </div>
  );
}
