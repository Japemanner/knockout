import { PixelHero } from '@/components/pixel/PixelHero'
import { Skeleton } from '@/components/ui/skeleton'

export default function BoardsLoading() {
  return (
    <div>
      <PixelHero scene="borden" />
      <div className="my-6 flex justify-end">
        <Skeleton className="h-9 w-32" />
      </div>
      <div className="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-3 xl:grid-cols-4 gap-4">
        {Array.from({ length: 8 }).map((_, i) => (
          <div key={i} className="border rounded-lg p-4 space-y-3">
            <Skeleton className="h-5 w-3/4" />
            <Skeleton className="h-4 w-1/2" />
          </div>
        ))}
      </div>
    </div>
  )
}