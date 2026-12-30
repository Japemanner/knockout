'use client'

import { Card, CardContent, CardDescription, CardHeader, CardTitle } from '@/components/ui/card'
import { PixelHero } from '@/components/pixel/PixelHero'
import Link from 'next/link'
import { Database, Palette } from 'lucide-react'
import { ThemeToggleSelect } from '@/components/theme/ThemeToggleSelect'

export default function SettingsPage() {
  return (
    <div>
      <PixelHero scene="instellingen" title="Instellingen" subtitle="Beheer je workspace configuratie" />

      <div className="mt-6 grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-3 gap-4">
        <Card>
          <CardHeader>
            <CardTitle className="text-lg flex items-center gap-2">
              <Palette className="h-5 w-5 text-muted-foreground" />
              Weergave
            </CardTitle>
            <CardDescription>
              Pas het uiterlijk van de applicatie aan
            </CardDescription>
          </CardHeader>
          <CardContent>
            <ThemeToggleSelect />
          </CardContent>
        </Card>

        <Link href="/settings/db">
          <Card className="hover:border-primary transition-colors cursor-pointer h-full">
            <CardHeader>
              <CardTitle className="text-lg flex items-center gap-2">
                <Database className="h-5 w-5 text-muted-foreground" />
                Database Connections
              </CardTitle>
              <CardDescription>
                Koppel externe PostgreSQL-databases voor dynamische CRUD-formulieren
              </CardDescription>
            </CardHeader>
          </Card>
        </Link>
      </div>
    </div>
  )
}
