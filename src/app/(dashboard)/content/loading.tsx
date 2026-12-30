import { PixelHero } from '@/components/pixel/PixelHero'
import { Skeleton } from '@/components/ui/skeleton'

export default function ContentLoading() {
  return (
    <div className="mx-auto max-w-5xl space-y-4">
      <PixelHero scene="content" />
      <div className="flex flex-wrap items-center gap-3">
        <Skeleton className="h-7 w-36" />
        <Skeleton className="ml-auto h-8 w-24" />
      </div>
      <div className="space-y-3">
        <Skeleton className="h-28 w-full rounded-lg" />
        <Skeleton className="h-16 w-full rounded-lg" />
        <Skeleton className="h-64 w-full rounded-lg" />
      </div>
    </div>
  )
}
