import { createClient, getUserId } from '@/lib/supabase/server'
import { PixelHero } from '@/components/pixel/PixelHero'
import { CreateBoardButton } from '@/components/kanban/CreateBoardButton'
import { BoardCard } from '@/components/kanban/BoardCard'
import type { Board } from '@/types/database.types'

export default async function BoardsPage() {
  const userId = await getUserId()
  if (!userId) return null

  const supabase = await createClient()
  const { data } = await supabase
    .from('kk_boards')
    .select('*')
    .eq('user_id', userId)
    .order('position', { ascending: true })

  const boards: Board[] = data ?? []

  return (
    <div>
      <PixelHero scene="borden" title="Borden" subtitle="Je Kanban-borden" />
      <div className="my-6 flex justify-end">
        <CreateBoardButton />
      </div>

      <div className="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-3 gap-4">
        {boards.length > 0 ? (
          boards.map((board: Board) => (
            <BoardCard
              key={board.id}
              id={board.id}
              name={board.name}
              is_inbox={board.is_inbox}
            />
          ))
        ) : (
          <p className="text-muted-foreground col-span-full text-center py-12">
            Nog geen borden. Maak je eerste bord aan met de knop hierboven.
          </p>
        )}
      </div>
    </div>
  )
}