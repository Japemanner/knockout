import { test, expect } from '@playwright/test'

// Thema "16-bit dorp": sprites bereikbaar zonder sessie, juiste lettertypes,
// en de onderbalk alleen op mobiel. Tests achter de login slaan over zonder sessie.

const ASSETS = [
  'dorp-dag', 'dorp-nacht', 'ring-dag', 'ring-nacht',
  'borden-dag', 'borden-nacht',
  'crud-dag', 'crud-nacht',
  'km-dag', 'km-nacht',
  'content-dag', 'content-nacht',
  'instellingen-dag', 'instellingen-nacht',
  'gras-dag', 'gras-nacht', 'voortgang-1', 'voortgang-2', 'voortgang-3', 'handschoen',
]

function skipIfNotLoggedIn(page: import('@playwright/test').Page) {
  if (page.url().includes('/login')) {
    test.skip(true, 'Niet ingelogd — login vereist')
    return true
  }
  return false
}

test.describe('pixelthema', () => {
  test('alle sprites worden als png geserveerd zonder sessie', async ({ request }) => {
    for (const name of ASSETS) {
      const response = await request.get(`/pixel/${name}.png`, { maxRedirects: 0 })
      expect(response.status(), name).toBe(200)
      expect(response.headers()['content-type'], name).toContain('image/png')
    }
  })

  test('loginpagina toont houten kader, bodyfont en kopfont', async ({ page }) => {
    await page.goto('/login')
    test.skip(!page.url().includes('/login'), 'Ingelogd: /login stuurt door')
    const styles = await page.evaluate(() => {
      const panel = document.querySelector('.pixel-panel')
      const heading = document.querySelector('h3')
      return {
        frame: panel ? getComputedStyle(panel).borderImageSource : '',
        body: getComputedStyle(document.body).fontFamily,
        heading: heading ? getComputedStyle(heading).fontFamily : '',
      }
    })
    expect(styles.frame).toContain('data:image/png')
    expect(styles.body).toMatch(/Jersey/)
    expect(styles.heading).toMatch(/Pixelify/)
  })

  test('onderbalk navigeert op mobiel en is verborgen op desktop', async ({ page }) => {
    await page.setViewportSize({ width: 390, height: 844 })
    await page.goto('/command-center')
    if (skipIfNotLoggedIn(page)) return

    const bar = page.getByRole('navigation', { name: 'Snelmenu' })
    await expect(bar.getByRole('link')).toHaveCount(5)
    await expect(bar.getByRole('link', { name: 'Home' })).toHaveAttribute('aria-current', 'page')

    await bar.getByRole('link', { name: 'Uren' }).click()
    await expect(page.getByRole('heading', { name: 'Urenregistratie' })).toBeVisible()
    await expect(bar.getByRole('link', { name: 'Uren' })).toHaveAttribute('aria-current', 'page')

    await page.setViewportSize({ width: 1280, height: 800 })
    await expect(bar).toBeHidden()
  })

  test('geen horizontale overloop op telefoonbreedte', async ({ page }) => {
    await page.setViewportSize({ width: 375, height: 812 })
    for (const path of ['/command-center', '/uren', '/km', '/boards', '/content', '/crud', '/settings']) {
      await page.goto(path)
      if (skipIfNotLoggedIn(page)) return
      const overflow = await page.evaluate(() => document.documentElement.scrollWidth - window.innerWidth)
      expect(overflow, path).toBeLessThanOrEqual(0)
    }
  })
})
