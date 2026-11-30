const IDENT = /^[A-Za-z_][A-Za-z0-9_]{0,62}$/
const MAX_IDENT_LENGTH = 63

// Strikte check voor namen die in een SQL-string worden geplakt (externe DB's).
export function assertIdent(name: unknown): string {
  if (typeof name !== 'string' || !IDENT.test(name)) throw new Error('Ongeldige naam')
  return name
}

export function assertIdents(names: unknown[]): string[] {
  return names.map(assertIdent)
}

// Lossere check voor kolomnamen die via PostgREST (JSON-keys) naar de eigen
// database gaan. Daar zijn gequote kolomnamen met spaties, hoofdletters of
// symbolen geldig (bijv. "factuur gemaakt" of "btw %"); PostgREST escapet ze
// zelf. We weren alleen wat nooit een geldige kolomnaam kan zijn.
export function assertColumnName(name: unknown): string {
  if (
    typeof name !== 'string' ||
    name.length === 0 ||
    name.length > MAX_IDENT_LENGTH ||
    name.includes('\u0000')
  ) {
    throw new Error('Ongeldige naam')
  }
  return name
}

export function assertColumnNames(names: unknown[]): string[] {
  return names.map(assertColumnName)
}
