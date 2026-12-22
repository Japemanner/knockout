'use server'

import { getAuthenticatedClient } from '@/lib/supabase/actions'
import { DEFAULT_BOARD_COLUMNS } from '@/lib/kanban/status'
import { revalidatePath } from 'next/cache'

export async function createBoard(data: { name: string }) {
  try {
    const { supabase, userId } = await getAuthenticatedClient()

    const { data: board, error } = await supabase
      .from('kk_boards')
      .insert({ name: data.name, user_id: userId })
      .select()
      .single()

    if (error || !board) return { id: '', error: error?.message ?? 'Kon bord niet aanmaken' }

    // Vaste kolomstructuur met vaste status per kolom (feature 032).
    const { error: columnError } = await supabase.from('kk_columns').insert(
      DEFAULT_BOARD_COLUMNS.map((column) => ({
        board_id: board.id,
        name: column.name,
        position: column.position,
        status: column.status,
      })),
    )

    if (columnError) return { id: board.id, error: columnError.message }

    revalidatePath('/boards')
    return { id: board.id }
  } catch (err) {
    return { id: '', error: err instanceof Error ? err.message : 'Onbekende fout' }
  }
}

export async function updateBoard(data: { boardId: string; name: string }) {
  try {
    const { supabase } = await getAuthenticatedClient()
    const { error } = await supabase.from('kk_boards').update({ name: data.name }).eq('id', data.boardId)
    if (error) return { success: false, error: error.message }
    revalidatePath('/boards')
    revalidatePath(`/boards/${data.boardId}`)
    return { success: true }
  } catch (err) {
    return { success: false, error: err instanceof Error ? err.message : 'Onbekende fout' }
  }
}

export async function deleteBoard(data: { boardId: string }) {
  try {
    const { supabase } = await getAuthenticatedClient()
    const { error } = await supabase.from('kk_boards').delete().eq('id', data.boardId)
    if (error) return { success: false, error: error.message }
    revalidatePath('/boards')
    return { success: true }
  } catch (err) {
    return { success: false, error: err instanceof Error ? err.message : 'Onbekende fout' }
  }
}

export async function reorderBoards(data: { orderedIds: string[] }) {
  try {
    const { supabase } = await getAuthenticatedClient()
    const { error } = await supabase.rpc('kk_reorder_boards', { p_board_ids: data.orderedIds })
    if (error) return { success: false, error: error.message }
    return { success: true }
  } catch (err) {
    return { success: false, error: err instanceof Error ? err.message : 'Onbekende fout' }
  }
}