import { PixelHero } from '@/components/pixel/PixelHero'
import { Skeleton } from '@/components/ui/skeleton'

export default function UrenLoading() {
  return (
    <div className="mx-auto max-w-5xl space-y-6">
      <PixelHero
        scene="field"
        title="Urenregistratie"
        subtitle="Houd je gewerkte uren per opdrachtgever bij"
      />
      <div className="flex items-center justify-end gap-2">
        <Skeleton className="h-9 w-24" />
        <Skeleton className="h-9 w-40" />
      </div>
      <Skeleton className="h-32 w-full rounded-lg" />
      <Skeleton className="h-40 w-full rounded-lg" />
      <Skeleton className="h-28 w-full rounded-lg" />
      <Skeleton className="h-64 w-full rounded-lg" />
    </div>
  )
}
