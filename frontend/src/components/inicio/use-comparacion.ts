import { queryOptions, useQuery } from '@tanstack/react-query'
import { apiFetch } from '@/lib/api/client'
import { useViajeStore } from '@/stores/viaje-store'
import { type ComparacionVisitas } from './comparacion-card'

export const comparacionQuery = (mes: number) =>
  queryOptions({
    queryKey: ['afluencia', 'comparacion', mes] as const,
    queryFn: ({ signal }) =>
      apiFetch<ComparacionVisitas>(`/afluencia/comparacion?mes=${mes}`, { signal }),
    // Son promedios históricos: no cambian mientras la página está abierta.
    staleTime: Infinity,
  })

/** El mes que ya eligió la persona para su viaje o, si aún no elige, el mes actual. */
export function useComparacion() {
  const mesElegido = useViajeStore((s) => s.preferencias.mes)
  const mes = mesElegido ?? new Date().getMonth() + 1
  return useQuery(comparacionQuery(mes))
}
