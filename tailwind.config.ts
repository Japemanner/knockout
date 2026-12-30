import type { Config } from 'tailwindcss'

export default {
  content: [
    './src/app/**/*.{js,ts,jsx,tsx,mdx}',
    './src/components/**/*.{js,ts,jsx,tsx,mdx}',
  ],
  darkMode: 'class',
  theme: {
    // Pixelstijl: rechte hoeken en randen van een hele spritepixel (2px).
    borderRadius: {
      none: '0',
      sm: '0',
      DEFAULT: '0',
      md: '0',
      lg: '0',
      xl: '0',
      '2xl': '0',
      full: '0',
      circle: '9999px',
    },
    extend: {
      fontFamily: {
        sans: ['var(--font-body)', 'system-ui', 'sans-serif'],
        pixel: ['var(--font-heading)', 'var(--font-body)', 'system-ui', 'sans-serif'],
      },
      // Jersey 20 is smal en laag; deze schaal is optisch gelijk aan de Tailwind-standaard.
      fontSize: {
        xs: ['1rem', '1.2rem'],
        sm: ['1.1875rem', '1.4rem'],
        base: ['1.25rem', '1.5rem'],
        lg: ['1.4375rem', '1.7rem'],
        xl: ['1.625rem', '1.9rem'],
        '2xl': ['1.875rem', '2.1rem'],
      },
      borderWidth: {
        DEFAULT: '2px',
      },
      boxShadow: {
        sm: 'inset 2px 2px 0 rgb(58 30 20 / 0.12)',
        DEFAULT: 'none',
        lg: '6px 6px 0 rgb(0 0 0 / 0.35)',
      },
      colors: {
        outline: 'hsl(var(--outline))',
        wood: {
          DEFAULT: 'hsl(var(--wood))',
          dark: 'hsl(var(--wood-dark))',
          light: 'hsl(var(--wood-light))',
          foreground: 'hsl(var(--wood-foreground))',
        },
        gold: '#ffd75a',
        yellow: {
          500: '#d98a00',
        },
        border: 'hsl(var(--border))',
        input: 'hsl(var(--input))',
        ring: 'hsl(var(--ring))',
        background: 'hsl(var(--background))',
        foreground: 'hsl(var(--foreground))',
        primary: {
          DEFAULT: 'hsl(var(--primary))',
          foreground: 'hsl(var(--primary-foreground))',
        },
        secondary: {
          DEFAULT: 'hsl(var(--secondary))',
          foreground: 'hsl(var(--secondary-foreground))',
        },
        destructive: {
          DEFAULT: 'hsl(var(--destructive))',
          foreground: 'hsl(var(--destructive-foreground))',
        },
        muted: {
          DEFAULT: 'hsl(var(--muted))',
          foreground: 'hsl(var(--muted-foreground))',
        },
        accent: {
          DEFAULT: 'hsl(var(--accent))',
          foreground: 'hsl(var(--accent-foreground))',
        },
        popover: {
          DEFAULT: 'hsl(var(--popover))',
          foreground: 'hsl(var(--popover-foreground))',
        },
        card: {
          DEFAULT: 'hsl(var(--card))',
          foreground: 'hsl(var(--card-foreground))',
        },
      },
    },
  },
  plugins: [],
} satisfies Config
