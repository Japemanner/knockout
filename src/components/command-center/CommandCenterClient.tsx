'use client'

import { PixelHero } from '@/components/pixel/PixelHero'
import { useAuthStore } from '@/store/authStore'
import { StarredKanbanSection } from '@/components/command-center/StarredKanbanSection'
import { PrioritiesSection } from '@/components/command-center/PrioritiesSection'
import type { StarredKanbanCard, StarredBoardColumns } from '@/app/(dashboard)/command-center/page'

export function CommandCenterClient({
  firstName,
  starredCards,
  boardColumns,
}: {
  firstName: string
  starredCards: StarredKanbanCard[]
  boardColumns: StarredBoardColumns
}) {
  const { profile } = useAuthStore()

  const displayName = firstName || profile?.full_name?.split(' ')[0] || 'gebruiker'

  return (
    <div className="space-y-6">
      <PixelHero
        scene="village"
        title={`Welkom terug, ${displayName}`}
        subtitle="Hier is een overzicht van je omgeving"
      />

      <div className="space-y-6">
        <PrioritiesSection />
        <StarredKanbanSection cards={starredCards} boardColumns={boardColumns} />
      </div>
    </div>
  )
}