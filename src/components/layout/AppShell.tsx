'use client'

import { useState, useCallback, useRef } from 'react'
import Image from 'next/image'
import Link from 'next/link'
import { usePathname } from 'next/navigation'
import { createClient } from '@/lib/supabase/client'
import { useAuthStore } from '@/store/authStore'
import { Button } from '@/components/ui/button'
import { Avatar } from '@/components/ui/avatar'
import { ThemeToggle } from '@/components/theme/ThemeToggle'
import { PixelIcon, type PixelIconName } from '@/components/pixel/PixelIcon'
import { cn } from '@/lib/utils'
import { 
  X,
  LogOut,
  BarChart3,
  Bot,
  Calculator,
  ExternalLink,
  Database,
  GitBranch,
  LineChart,
  Shield,
  Workflow,
  Hexagon,
  TrendingUp,
  Mail,
  Send,
  Eye
} from 'lucide-react'

const navItems: { href: string; label: string; icon: PixelIconName; external: boolean }[] = [
  { href: '/command-center', label: 'Command Center', icon: 'home', external: false },
  { href: '/boards', label: 'Borden', icon: 'board', external: false },
  { href: '/crud', label: 'CRUD', icon: 'database', external: false },
  { href: '/uren', label: 'Uren', icon: 'clock', external: false },
  { href: '/km', label: 'Kilometers', icon: 'car', external: false },
  { href: '/content', label: 'Content', icon: 'bulb', external: false },
  { href: '/settings', label: 'Instellingen', icon: 'settings', external: false },
]

const externalLinks = [
  { href: 'https://mijn.amfico.nl/', label: 'Amfico', icon: Shield },
  { href: 'https://jape-darwin.netlify.app/', label: 'Darwin', icon: Bot },
  { href: 'http://5.189.133.117:3000/login', label: 'Grafana', icon: LineChart },
  { href: 'https://ui.honeycomb.io/', label: 'Honeycomb', icon: Hexagon },
  { href: 'https://app.mailerlite.com/', label: 'Mailerlite', icon: Send },
  { href: 'https://eu.smith.langchain.com/', label: 'LangSmith', icon: GitBranch },
  { href: 'https://mail.cirrux.co/inbox', label: 'Mail', icon: Mail },
  { href: 'https://dashboards.jaaphoeve.com/', label: 'Metabase', icon: BarChart3 },
  { href: 'https://process.jaaphoeve.com/projects/', label: 'N8N', icon: Workflow },
  { href: 'https://eu.posthog.com/', label: 'PostHog', icon: TrendingUp },
  { href: 'https://supabase.com/dashboard/org/uugfxsnmwvodxsxcbqub', label: 'Supabase', icon: Database },
  { href: 'https://clarity.microsoft.com', label: 'MS Clarity', icon: Eye },
  { href: 'https://portaal.hrsg.nl/', label: 'Exact', icon: Calculator },
]

// Vaste onderbalk op mobiel; CRUD, instellingen en externe links staan in het menu.
const mobileNavItems: { href: string; label: string; icon: PixelIconName }[] = [
  { href: '/command-center', label: 'Home', icon: 'home' },
  { href: '/boards', label: 'Borden', icon: 'board' },
  { href: '/uren', label: 'Uren', icon: 'clock' },
  { href: '/km', label: 'Km', icon: 'car' },
  { href: '/content', label: 'Content', icon: 'bulb' },
]

export function AppShell({ children }: { children: React.ReactNode }) {
  const pathname = usePathname()
  const { profile } = useAuthStore()
  const [sidebarOpen, setSidebarOpen] = useState(false)

  const isAdmin = profile?.role === 'admin'

  const supabaseRef = useRef<ReturnType<typeof createClient> | null>(null)
  const getSupabase = useCallback(() => {
    if (!supabaseRef.current) supabaseRef.current = createClient()
    return supabaseRef.current
  }, [])

  const handleSignOut = useCallback(async () => {
    const supabase = getSupabase()
    await supabase.auth.signOut()
    useAuthStore.getState().signOut()
    // Use a full navigation so the Next.js client router cache is cleared.
    window.location.assign('/login')
  }, [getSupabase])

  const sidebarContent = (
    <>
      <div className="flex items-center justify-between mb-8">
        <Link href="/boards" className="flex items-center gap-2 font-pixel text-xl font-semibold">
          <Image src="/pixel/handschoen.png" alt="" width={40} height={40} unoptimized className="pixel-art" />
          Knockout
        </Link>
        <button className="p-2 lg:hidden" aria-label="Menu sluiten" onClick={() => setSidebarOpen(false)}>
          <X className="h-5 w-5" />
        </button>
      </div>
      <nav className="flex-1 flex flex-col gap-1 overflow-y-auto p-0.5">
        {navItems
          .filter((item) => {
            if (item.href === '/settings') return isAdmin
            return true
          })
          .map((item) => (
            <Link
              key={item.href}
              href={item.href}
              onClick={() => setSidebarOpen(false)}
              className={cn(
                'flex items-center gap-3 px-3 py-2 rounded-md text-sm transition-colors',
                pathname === item.href || pathname.startsWith(item.href + '/')
                  ? 'bg-gold text-[#3a1e14] shadow-[inset_0_0_0_2px_#fff3b0,0_0_0_2px_hsl(var(--outline))]'
                  : 'text-wood-foreground hover:bg-wood-dark'
              )}
            >
              <PixelIcon name={item.icon} />
              {item.label}
            </Link>
          ))}
        {externalLinks.length > 0 && (
          <>
            <div className="mt-4 mb-1 px-3 text-xs font-medium text-wood-foreground uppercase tracking-wider">
              Extern
            </div>
            {externalLinks.map((item) => (
              <a
                key={item.href}
                href={item.href}
                target="_blank"
                rel="noopener noreferrer"
                className="flex items-center gap-3 px-3 py-2 rounded-md text-sm transition-colors text-wood-foreground hover:bg-wood-dark"
              >
                <item.icon className="h-4 w-4" />
                {item.label}
                <ExternalLink className="h-3 w-3 ml-auto" />
              </a>
            ))}
          </>
        )}
      </nav>
      <div className="border-t border-wood-light pt-4 flex items-center gap-3 mt-auto">
        <Avatar fallback={profile?.full_name ?? undefined} size="sm" />
        <div className="flex-1 min-w-0">
          <p className="text-sm font-medium truncate">{profile?.full_name ?? 'Gebruiker'}</p>
          <p className="text-xs truncate">{profile?.role ?? 'member'}</p>
        </div>
        <ThemeToggle />
        <Button variant="ghost" size="icon" onClick={handleSignOut}>
          <LogOut className="h-4 w-4" />
        </Button>
      </div>
    </>
  )

  return (
    <div className="min-h-screen">
      <button
        className="fixed top-3 right-3 z-40 flex h-12 w-12 items-center justify-center bg-wood text-wood-foreground pixel-button lg:hidden"
        aria-label="Menu openen"
        onClick={() => setSidebarOpen(true)}
      >
        <PixelIcon name="menu" />
      </button>

      {sidebarOpen && (
        <div className="fixed inset-0 z-50 lg:hidden">
          <div className="fixed inset-0 bg-black/50" onClick={() => setSidebarOpen(false)} />
          <div className="fixed inset-y-0 left-0 w-64 bg-wood text-wood-foreground border-r-4 border-outline p-4 flex flex-col">
            {sidebarContent}
          </div>
        </div>
      )}

      <aside className="fixed inset-y-0 left-0 w-64 bg-wood text-wood-foreground border-r-4 border-outline p-4 flex-col hidden lg:flex">
        {sidebarContent}
      </aside>

      <main className="lg:pl-64 min-h-screen">
        <div className="p-4 lg:p-8 pt-20 lg:pt-8 pb-28 lg:pb-8">
          {children}
        </div>
      </main>

      <div
        role="navigation"
        aria-label="Snelmenu"
        className="fixed inset-x-0 bottom-0 z-30 flex gap-1.5 border-t-4 border-outline bg-wood px-2 pt-2.5 pb-[calc(0.625rem+env(safe-area-inset-bottom))] lg:hidden"
      >
        {mobileNavItems.map((item) => {
          const active = pathname === item.href || pathname.startsWith(item.href + '/')
          return (
            <Link
              key={item.href}
              href={item.href}
              aria-current={active ? 'page' : undefined}
              className={cn(
                'flex min-h-[56px] min-w-0 flex-1 flex-col items-center justify-center gap-1 text-xs shadow-[0_0_0_2px_hsl(var(--outline))]',
                active ? 'bg-gold text-[#3a1e14]' : 'bg-wood-dark text-wood-foreground'
              )}
            >
              <PixelIcon name={item.icon} />
              {item.label}
            </Link>
          )
        })}
      </div>
    </div>
  )
}
