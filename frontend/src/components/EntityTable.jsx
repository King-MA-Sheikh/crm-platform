function formatCell(field, value) {
  if (value === null || value === undefined || value === "") return "—";
  if (field.type === "json") return <code className="text-xs text-graphite-500">{JSON.stringify(value)}</code>;
  if (field.type === "boolean") return value ? "Yes" : "No";
  if (field.type === "select") {
    const match = field.choices?.find((c) => c.value === value);
    return match ? match.label : value;
  }
  return String(value);
}

export default function EntityTable({ entity, records, onEdit, onDelete }) {
  const columns = entity.fields.filter((f) => f.type !== "json" || f.readOnly === false);

  if (records.length === 0) {
    return (
      <div className="rounded-lg border border-dashed border-graphite-200 bg-white px-6 py-12 text-center">
        <p className="text-sm font-medium text-graphite-700">No {entity.pluralLabel.toLowerCase()} yet</p>
        <p className="mt-1 text-sm text-graphite-400">Create the first one using the button above.</p>
      </div>
    );
  }

  return (
    <div className="overflow-hidden rounded-lg border border-graphite-100 bg-white">
      <table className="w-full text-left text-sm">
        <thead className="bg-graphite-50 text-xs uppercase tracking-wide text-graphite-500">
          <tr>
            {columns.map((field) => (
              <th key={field.name} className="px-4 py-3 font-medium">
                {field.label}
              </th>
            ))}
            <th className="px-4 py-3 font-medium text-right">Actions</th>
          </tr>
        </thead>
        <tbody className="divide-y divide-graphite-100">
          {records.map((record) => (
            <tr key={record.id} className="hover:bg-graphite-50">
              {columns.map((field) => (
                <td key={field.name} className="px-4 py-3 text-graphite-700">
                  {formatCell(field, record[field.name])}
                </td>
              ))}
              <td className="px-4 py-3 text-right">
                <button
                  type="button"
                  onClick={() => onEdit(record)}
                  className="focus-ring rounded px-2 py-1 text-xs font-medium text-graphite-600 hover:bg-graphite-100"
                >
                  Edit
                </button>
                <button
                  type="button"
                  onClick={() => onDelete(record)}
                  className="focus-ring rounded px-2 py-1 text-xs font-medium text-signal-danger hover:bg-red-50"
                >
                  Delete
                </button>
              </td>
            </tr>
          ))}
        </tbody>
      </table>
    </div>
  );
}
