import { useState } from "react";

function initialValueFor(field) {
  if (field.type === "json") return field.jsonHint || "{}";
  if (field.type === "boolean") return false;
  return "";
}

export default function EntityForm({ entity, initialData, onSubmit, onCancel, submitting }) {
  const editableFields = entity.fields.filter((f) => !f.readOnly);

  const [values, setValues] = useState(() => {
    const base = {};
    for (const field of editableFields) {
      const existing = initialData?.[field.name];
      if (field.type === "json") {
        base[field.name] = existing !== undefined ? JSON.stringify(existing, null, 2) : initialValueFor(field);
      } else {
        base[field.name] = existing !== undefined && existing !== null ? existing : initialValueFor(field);
      }
    }
    return base;
  });
  const [errors, setErrors] = useState({});

  function handleChange(name, value) {
    setValues((prev) => ({ ...prev, [name]: value }));
  }

  function handleSubmit(e) {
    e.preventDefault();
    const payload = {};
    const nextErrors = {};

    for (const field of editableFields) {
      const raw = values[field.name];
      if (field.type === "json") {
        try {
          payload[field.name] = raw.trim() === "" ? {} : JSON.parse(raw);
        } catch {
          nextErrors[field.name] = "Must be valid JSON.";
        }
      } else if (field.type === "number") {
        payload[field.name] = raw === "" ? null : raw;
      } else {
        payload[field.name] = raw;
      }
    }

    if (Object.keys(nextErrors).length > 0) {
      setErrors(nextErrors);
      return;
    }

    onSubmit(payload, setErrors);
  }

  return (
    <form onSubmit={handleSubmit} className="space-y-4">
      {editableFields.map((field) => (
        <div key={field.name}>
          <label className="mb-1 block text-sm font-medium text-graphite-700" htmlFor={field.name}>
            {field.label}
            {field.required && <span className="text-signal-danger"> *</span>}
          </label>

          {field.type === "select" ? (
            <select
              id={field.name}
              className="focus-ring w-full rounded-md border border-graphite-200 bg-white px-3 py-2 text-sm"
              value={values[field.name]}
              required={field.required}
              onChange={(e) => handleChange(field.name, e.target.value)}
            >
              <option value="" disabled>
                Select...
              </option>
              {field.choices?.map((choice) => (
                <option key={choice.value} value={choice.value}>
                  {choice.label}
                </option>
              ))}
            </select>
          ) : field.type === "json" ? (
            <textarea
              id={field.name}
              rows={5}
              className="focus-ring w-full rounded-md border border-graphite-200 bg-graphite-950 px-3 py-2 font-mono text-xs text-graphite-100"
              value={values[field.name]}
              onChange={(e) => handleChange(field.name, e.target.value)}
            />
          ) : (
            <input
              id={field.name}
              type={field.type === "number" ? "number" : field.type === "email" ? "email" : "text"}
              step={field.type === "number" ? "any" : undefined}
              className="focus-ring w-full rounded-md border border-graphite-200 bg-white px-3 py-2 text-sm"
              value={values[field.name]}
              required={field.required}
              onChange={(e) => handleChange(field.name, e.target.value)}
            />
          )}

          {field.helpText && <p className="mt-1 text-xs text-graphite-400">{field.helpText}</p>}
          {errors[field.name] && <p className="mt-1 text-xs text-signal-danger">{errors[field.name]}</p>}
        </div>
      ))}

      {errors.__all__ && <p className="text-sm text-signal-danger">{errors.__all__}</p>}

      <div className="flex justify-end gap-2 pt-2">
        <button
          type="button"
          onClick={onCancel}
          className="focus-ring rounded-md px-4 py-2 text-sm font-medium text-graphite-600 hover:bg-graphite-50"
        >
          Cancel
        </button>
        <button
          type="submit"
          disabled={submitting}
          className="focus-ring rounded-md bg-graphite-950 px-4 py-2 text-sm font-medium text-white hover:bg-graphite-800 disabled:opacity-50"
        >
          {submitting ? "Saving…" : "Save"}
        </button>
      </div>
    </form>
  );
}
