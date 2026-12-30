interface PixelHeroProps {
  scene: 'village' | 'field'
  /** Weglaten in loading.tsx: tijdens streaming staan fallback en pagina kort samen in de DOM. */
  title?: string
  subtitle?: string
}

// Tailwind vindt alleen volledig uitgeschreven klassen.
const SCENES = {
  village: 'h-64 bg-[image:var(--pixel-village)] bg-[length:1920px_256px]',
  field: 'h-[124px] bg-[image:var(--pixel-field)] bg-[length:1920px_124px]',
} as const

/** Paginakop met illustratie; loopt op mobiel tot de schermranden door. */
export function PixelHero({ scene, title, subtitle }: PixelHeroProps) {
  return (
    <div
      className={`pixel-scene relative -mx-4 -mt-20 lg:mx-0 lg:mt-0 lg:border-2 lg:border-outline ${SCENES[scene]}`}
    >
      {title && (
        <div className="absolute left-3 top-3 max-w-[calc(100%-5.5rem)] border-2 border-outline bg-background px-3 py-1.5 shadow-[inset_0_0_0_2px_hsl(var(--wood-light)),0_4px_0_hsl(var(--outline))] lg:left-4 lg:top-4">
          <h1 className="text-xl font-semibold">{title}</h1>
          <p className="hidden text-sm text-muted-foreground sm:block">{subtitle}</p>
        </div>
      )}
    </div>
  )
}
