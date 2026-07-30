/** @type {import('tailwindcss').Config} */
export default {
  content: ["./index.html", "./src/**/*.{js,jsx}"],
  theme: {
    extend: {
      colors: {
        graphite: {
          950: "#0B0D12",
          900: "#111420",
          800: "#181C2A",
          700: "#232838",
          600: "#333A4E",
          500: "#4B5468",
          400: "#6B7488",
          300: "#98A0B3",
          200: "#C7CCD9",
          100: "#E7E9EF",
          50: "#F6F7FA",
        },
        workspace: {
          edupulse: "#7C5CFC",
          cloudmetric: "#12B8A6",
        },
        signal: {
          danger: "#E5484D",
          warning: "#F2A93B",
          success: "#2EAD6B",
        },
      },
      fontFamily: {
        display: ["\"Space Grotesk\"", "system-ui", "sans-serif"],
        sans: ["Inter", "system-ui", "sans-serif"],
        mono: ["\"JetBrains Mono\"", "ui-monospace", "monospace"],
      },
    },
  },
  plugins: [],
};
