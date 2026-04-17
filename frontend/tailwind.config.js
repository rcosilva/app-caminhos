/** @type {import('tailwindcss').Config} */
export default {
  content: ["./index.html", "./src/**/*.{js,ts,jsx,tsx}"],
  theme: {
    extend: {
      colors: {
        brand: {
          50: "#f5f7fa",
          100: "#e4e9f0",
          500: "#3c6ea0",
          600: "#2e5680",
          700: "#244668",
        },
      },
    },
  },
  plugins: [],
};
