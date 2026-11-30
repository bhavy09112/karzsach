/** @type {import('tailwindcss').Config} */
export default {
  content: ['./index.html', './src/**/*.{ts,tsx}'],
  theme: {
    extend: {
      colors: {
        paper: '#F6F3EC',
        card: '#FFFDF8',
        ink: { DEFAULT: '#16191D', soft: '#3D434B', muted: '#5A616B' },
        line: '#D9D3C6',
        accent: { DEFAULT: '#0E5A5F', dark: '#0A4246', tint: '#E3EFEE' },
        trap: { DEFAULT: '#A4211A', tint: '#FBE9E6', line: '#E7B4AD' },
        caution: { DEFAULT: '#7A4B00', tint: '#FDF1DA', line: '#E8C98A' },
        fair: { DEFAULT: '#1D6338', tint: '#E4F2E8', line: '#A9D1B6' },
      },
      fontFamily: {
        display: ['"Tiro Devanagari Hindi"', 'Georgia', 'serif'],
        sans: ['Mukta', 'system-ui', '-apple-system', '"Segoe UI"', 'sans-serif'],
      },
      maxWidth: { app: '40rem' },
    },
  },
  plugins: [],
};
