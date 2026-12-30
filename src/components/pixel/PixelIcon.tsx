import { cn } from '@/lib/utils'

// Iconen op een raster van 11 pixels; elk padsegment is een horizontale rij pixels.
const ICONS = {
  home: { width: 11, height: 10, path: 'M4 0h2v1h-2zM3 1h4v1h-4zM2 2h6v1h-6zM1 3h8v1h-8zM0 4h10v1h-10zM1 5h8v1h-8zM1 6h2v1h-2zM7 6h2v1h-2zM1 7h2v1h-2zM7 7h2v1h-2zM1 8h2v1h-2zM4 8h2v1h-2zM7 8h2v1h-2zM1 9h2v1h-2zM4 9h2v1h-2zM7 9h2v1h-2z' },
  board: { width: 11, height: 10, path: 'M0 0h3v1h-3zM4 0h3v1h-3zM8 0h3v1h-3zM0 1h1v1h-1zM2 1h1v1h-1zM4 1h1v1h-1zM6 1h1v1h-1zM8 1h1v1h-1zM10 1h1v1h-1zM0 2h1v1h-1zM2 2h1v1h-1zM4 2h1v1h-1zM6 2h1v1h-1zM8 2h3v1h-3zM0 3h1v1h-1zM2 3h1v1h-1zM4 3h3v1h-3zM0 4h3v1h-3zM8 4h3v1h-3zM4 5h3v1h-3zM8 5h1v1h-1zM10 5h1v1h-1zM0 6h3v1h-3zM4 6h1v1h-1zM6 6h1v1h-1zM8 6h1v1h-1zM10 6h1v1h-1zM0 7h1v1h-1zM2 7h1v1h-1zM4 7h1v1h-1zM6 7h1v1h-1zM8 7h1v1h-1zM10 7h1v1h-1zM0 8h1v1h-1zM2 8h1v1h-1zM4 8h3v1h-3zM8 8h3v1h-3zM0 9h3v1h-3z' },
  database: { width: 11, height: 10, path: 'M2 0h7v1h-7zM1 1h1v1h-1zM9 1h1v1h-1zM1 2h2v1h-2zM8 2h2v1h-2zM1 3h1v1h-1zM3 3h5v1h-5zM9 3h1v1h-1zM1 4h1v1h-1zM9 4h1v1h-1zM1 5h2v1h-2zM8 5h2v1h-2zM1 6h1v1h-1zM3 6h5v1h-5zM9 6h1v1h-1zM1 7h1v1h-1zM9 7h1v1h-1zM1 8h2v1h-2zM8 8h2v1h-2zM3 9h5v1h-5z' },
  clock: { width: 11, height: 10, path: 'M3 0h5v1h-5zM2 1h1v1h-1zM8 1h1v1h-1zM1 2h1v1h-1zM5 2h1v1h-1zM9 2h1v1h-1zM0 3h1v1h-1zM5 3h1v1h-1zM10 3h1v1h-1zM0 4h1v1h-1zM5 4h1v1h-1zM10 4h1v1h-1zM0 5h1v1h-1zM5 5h3v1h-3zM10 5h1v1h-1zM0 6h1v1h-1zM10 6h1v1h-1zM1 7h1v1h-1zM9 7h1v1h-1zM2 8h1v1h-1zM8 8h1v1h-1zM3 9h5v1h-5z' },
  car: { width: 11, height: 10, path: 'M2 1h6v1h-6zM1 2h2v1h-2zM5 2h1v1h-1zM7 2h2v1h-2zM1 3h1v1h-1zM5 3h1v1h-1zM8 3h1v1h-1zM0 4h11v1h-11zM0 5h11v1h-11zM0 6h2v1h-2zM3 6h5v1h-5zM9 6h2v1h-2zM1 7h3v1h-3zM7 7h3v1h-3zM2 8h1v1h-1zM8 8h1v1h-1z' },
  bulb: { width: 11, height: 10, path: 'M3 0h5v1h-5zM2 1h1v1h-1zM8 1h1v1h-1zM1 2h1v1h-1zM4 2h1v1h-1zM9 2h1v1h-1zM1 3h1v1h-1zM3 3h1v1h-1zM9 3h1v1h-1zM1 4h1v1h-1zM9 4h1v1h-1zM2 5h1v1h-1zM8 5h1v1h-1zM3 6h1v1h-1zM7 6h1v1h-1zM3 7h5v1h-5zM3 9h5v1h-5z' },
  settings: { width: 11, height: 11, path: 'M5 0h1v1h-1zM2 1h1v1h-1zM4 1h3v1h-3zM8 1h1v1h-1zM1 2h9v1h-9zM2 3h2v1h-2zM7 3h2v1h-2zM1 4h2v1h-2zM8 4h2v1h-2zM0 5h3v1h-3zM8 5h3v1h-3zM1 6h2v1h-2zM8 6h2v1h-2zM2 7h2v1h-2zM7 7h2v1h-2zM1 8h9v1h-9zM2 9h1v1h-1zM4 9h3v1h-3zM8 9h1v1h-1zM5 10h1v1h-1z' },
  menu: { width: 11, height: 10, path: 'M0 0h11v1h-11zM0 1h11v1h-11zM0 4h11v1h-11zM0 5h11v1h-11zM0 8h11v1h-11zM0 9h11v1h-11z' },
} as const

export type PixelIconName = keyof typeof ICONS

export function PixelIcon({ name, className }: { name: PixelIconName; className?: string }) {
  const icon = ICONS[name]
  return (
    <svg
      width={icon.width * 2}
      height={icon.height * 2}
      viewBox={`0 0 ${icon.width} ${icon.height}`}
      shapeRendering="crispEdges"
      fill="currentColor"
      aria-hidden="true"
      className={cn('shrink-0', className)}
    >
      <path d={icon.path} />
    </svg>
  )
}
