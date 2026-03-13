export default {
  content: [
    "./index.html",
    "./src/**/*.{vue,js,ts,jsx,tsx}",
  ],
  theme: {
    extend: {
      colors: {
        'miwa-quartz': '#FAFAFA',
        'miwa-quartz-secondary': '#F5F5F5',
        'miwa-rivera': '#6B9080',
        'miwa-rivera-light': '#A4C3B2',
        'miwa-rivera-dark': '#4A6B5E',
        'miwa-violet': '#9B7EBD',
        'miwa-violet-light': '#C5B3D9',
        'miwa-violet-subtle': 'rgba(155, 126, 189, 0.1)',
        'miwa-text-dark': '#1A1A1A',
        'miwa-text-muted': '#6B6B6B',
        'miwa-glass-bg': 'rgba(255, 255, 255, 0.7)',
        'miwa-glass-border': 'rgba(255, 255, 255, 0.3)',
      },
      backdropBlur: {
        'miwa': '10px',
      },
      borderRadius: {
        'xl': '32px',
        'lg': '20px',
      },
      boxShadow: {
        'miwa-glass': '0 8px 32px rgba(0, 0, 0, 0.08)',
      },
    },
  },
  plugins: [],
}
