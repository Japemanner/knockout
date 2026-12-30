import { PixelHero } from '@/components/pixel/PixelHero'

export default function Loading() {
  return (
    <div className="space-y-6">
      <PixelHero scene="village" />
      <div className="h-32 w-full bg-muted animate-pulse rounded-lg" />
      <div className="h-32 w-full bg-muted animate-pulse rounded-lg" />
    </div>
  )
}