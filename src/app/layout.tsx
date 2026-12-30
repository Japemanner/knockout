import type { Metadata } from 'next'
import { Jersey_20, Pixelify_Sans } from 'next/font/google'
import { Providers } from '@/components/providers'
import '@/app/globals.css'

const bodyFont = Jersey_20({ weight: '400', subsets: ['latin', 'latin-ext'], variable: '--font-body' })
// Alleen voor koppen: in Pixelify Sans lezen de 4 en 5 als 8 en S, dus geen cijferreeksen erin zetten.
const headingFont = Pixelify_Sans({ subsets: ['latin', 'latin-ext'], variable: '--font-heading' })

export const metadata: Metadata = {
  icons: {
    icon: [
      { url: '/favicon.png', sizes: '32x32' },
    ],
    apple: '/apple-touch-icon.png',
  },
}

export default function RootLayout({ children }: { children: React.ReactNode }) {
  return (
    <html lang="nl" className={`${bodyFont.variable} ${headingFont.variable}`}>
      <body>
        <Providers>{children}</Providers>
      </body>
    </html>
  )
}