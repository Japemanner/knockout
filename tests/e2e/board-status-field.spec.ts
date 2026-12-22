import { test, expect, type Page } from '@playwright/test'

// Feature 032: deadline en status staan niet meer op de kaart zelf. De status
// hangt aan de kolom en is alleen in het kolomhoofd zichtbaar. Verifieert:
// geen deadline/status in het detailvenster, geen datum op tegels, en de status
// volgt de kolom bij slepen en blijft na herladen. Zonder login: skip.

async function skipIfNotLoggedIn(page: Page): Promise<boolean> {
  if (page.url().includes('/login')) {
    test.skip(true, 'Niet ingelogd — test overgeslagen')
    return true
  }
  return false
}

async function openFirstBoard(page: Page): Promise<string | null> {
  await page.goto('/boards')
  if (await skipIfNotLoggedIn(page)) return null

  const boardLinks = page.locator('a[href^="/boards/"]:not([href$="/boards"])')
  if (await boardLinks.count() === 0) {
    test.skip(true, 'Geen borden beschikbaar')
    return null
  }

  const href = await boardLinks.first().getAttribute('href')
  if (!href) {
    test.skip(true, 'Kon bord-URL niet ophalen')
    return null
  }

  await page.goto(href)
  await page.waitForLoadState('networkidle')
  return href
}

test.describe('statusveld op de kaart', () => {
  test('detailvenster toont geen deadline en geen status', async ({ page }) => {
    await openFirstBoard(page)

    const cards = page.locator('[data-testid^="column-"] .cursor-grab')
    if (await cards.count() === 0) {
      test.skip(true, 'Geen kaarten op dit bord — detailvenster niet testbaar')
      return
    }

    await cards.first().click()
    const dialog = page.getByRole('dialog')
    await expect(dialog).toBeVisible()

    // Geen deadline-veld en geen deadline-label meer
    await expect(dialog.getByText('Deadline')).toHaveCount(0)
    await expect(dialog.locator('input[type="date"]')).toHaveCount(0)

    // Ook geen statusveld of statusbadge op de kaart: de status staat in het
    // kolomhoofd, niet op de kaart
    await expect(dialog.getByText('Status', { exact: true })).toHaveCount(0)
    await expect(dialog.getByTestId('card-status')).toHaveCount(0)
  })

  test('kaarttegels tonen geen deadline-datum meer', async ({ page }) => {
    await openFirstBoard(page)

    const columns = page.locator('[data-testid^="column-"]')
    if (await columns.count() === 0) {
      test.skip(true, 'Geen kolommen op dit bord')
      return
    }

    // Geen enkele dd-mm-jjjj datum meer binnen de kolommen
    const datePattern = /\b\d{1,2}-\d{1,2}-\d{4}\b/
    const tileTexts = await columns.allInnerTexts()
    for (const text of tileTexts) {
      expect(datePattern.test(text)).toBe(false)
    }
  })

  test('slepen naar Waiting wijzigt de status en die blijft na herladen', async ({ page }) => {
    const boardHref = await openFirstBoard(page)
    if (!boardHref) return

    const backlog = page.locator('[data-testid="column-todo"]')
    const waiting = page.locator('[data-testid="column-waiting"]')
    await expect(waiting).toBeVisible()

    const backlogCards = backlog.locator('.cursor-grab')
    if (await backlogCards.count() === 0) {
      test.skip(true, 'Geen kaarten in Backlog — sleep-test niet mogelijk')
      return
    }

    const sourceCard = backlogCards.first()
    const cardTitle = (await sourceCard.locator('span.truncate').first().textContent())?.trim()
    expect(cardTitle).toBeTruthy()

    // Slepen van Backlog naar Waiting
    await sourceCard.hover()
    await page.mouse.down()
    await waiting.hover()
    await page.mouse.up()

    // Optimistische update: kaart staat nu in Waiting
    await expect(waiting.locator(`span.truncate:has-text("${cardTitle}")`)).toBeVisible({ timeout: 5000 })

    // Status van de kolom is "Wachten op reactie" (data-correctheid, niet alleen bestaan)
    await expect(waiting.getByTestId('column-status')).toHaveText('Wachten op reactie')

    // Persistent: na herladen ligt de kaart er nog, met de status van die kolom
    await page.reload()
    await page.waitForLoadState('networkidle')
    const movedCard = page.locator('[data-testid="column-waiting"] .cursor-grab', { hasText: cardTitle! })
    await expect(movedCard.first()).toBeVisible({ timeout: 5000 })
    await expect(page.locator('[data-testid="column-waiting"]').getByTestId('column-status')).toHaveText('Wachten op reactie')
  })
})

test.describe('snel vastleggen', () => {
  // QuickCaptureWidget is op dit moment niet op een route aangesloten; het
  // deadline-veld is daarom op codeniveau verwijderd en met een grep-check in
  // T028 geborgd in plaats van met een e2e-test.
  test('geen deadline-veld in de snelle invoer (codeniveau)', async () => {
    const { readFileSync } = await import('node:fs')
    const source = readFileSync('src/components/tasks/QuickCaptureWidget.tsx', 'utf8')
    expect(source).not.toContain('deadline')
    expect(source).not.toContain('type="date"')
  })
})
