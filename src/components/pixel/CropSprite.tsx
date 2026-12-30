import Image from 'next/image'

/** Gewas dat meegroeit met de voortgang: kiem, plant, oogst. */
export function CropSprite({ percentage }: { percentage: number }) {
  const stage = percentage >= 100 ? 3 : percentage >= 50 ? 2 : 1
  return (
    <Image
      src={`/pixel/plant-${stage}.png`}
      alt=""
      width={48}
      height={48}
      unoptimized
      className="pixel-art shrink-0"
    />
  )
}
