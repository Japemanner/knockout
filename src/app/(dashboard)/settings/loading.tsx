import { PixelHero } from '@/components/pixel/PixelHero'
import { Skeleton } from '@/components/ui/skeleton'

export default function SettingsLoading() {
  return (
    <div>
      <PixelHero scene="instellingen" />
      <div className="mt-6 space-y-6">
        <div className="border rounded-lg p-6 space-y-4">
          <Skeleton className="h-5 w-32" />
          <Skeleton className="h-10 w-full max-w-md" />
          <Skeleton className="h-10 w-full max-w-md" />
          <Skeleton className="h-9 w-32" />
        </div>
      </div>
    </div>
  )
}