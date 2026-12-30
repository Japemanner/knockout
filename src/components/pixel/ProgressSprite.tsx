import Image from 'next/image'

/** Voortgang per opdrachtgever: bokszak, handschoen, kampioensriem. */
export function ProgressSprite({ percentage }: { percentage: number }) {
  const stage = percentage >= 100 ? 3 : percentage >= 50 ? 2 : 1
  return (
    <Image
      src={`/pixel/voortgang-${stage}.png`}
      alt=""
      width={48}
      height={48}
      unoptimized
      className="pixel-art shrink-0"
    />
  )
}
